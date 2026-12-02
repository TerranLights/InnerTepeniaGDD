#!/bin/bash
# usage: close_p10b.sh <10B part 1|A|2>   (Kunlun Phase 10, Stage 10B; 2026-12-02 from the 10A script; 2026-12-01)
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
n="$1"; case "$n" in 1) OUT=04.10B1_Catalog_Consolidation.md;; A) OUT=04.10BA_Process_A_Catalog.md;; *) OUT=04_Phase_10_Catalog.md;; esac; W=$S/p10b$n; E="$P/.t8_Phase10B${n}_readers"; mkdir -p "$E"
for x in A B C; do cp "$W/$x/reader_$x.md" "$E/"; cp "$W/r3_reply_$x.md" "$P/.t8_Phase10B${n}_round3_reader$x.md"; done
cp "$W/round2_run1.txt" "$W/merge_prompt.txt" "$E/"; for f in round2_run2.txt; do [ -f "$W/$f" ] && cp "$W/$f" "$E/"; done
cd "$U" && bash Kunlun_Run_Briefs/tools/close_checks.sh "$OUT" ".t8_required_04_Phase_10B$n.txt" "$U/Kunlun_Run_Briefs/step_4/p10b/T8_brief_04_Phase_10B$n.md" ".t8_Phase10B${n}_readers" run1
echo "lines: merged $(wc -l < "$P/$OUT") · A $(wc -l < "$E/reader_A.md") · B $(wc -l < "$E/reader_B.md") · C $(wc -l < "$E/reader_C.md")"
