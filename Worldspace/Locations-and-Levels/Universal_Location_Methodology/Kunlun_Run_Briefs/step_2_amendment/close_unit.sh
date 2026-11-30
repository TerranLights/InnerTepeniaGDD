#!/bin/bash
# usage: close_unit.sh <unit>   copies reader outputs, Round 2 and Round 3 replies and merge prompt into the pass folder, runs close checks and miss classes
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/47bf393e-2aef-45d5-8954-60b2a809ff2d/scratchpad/t8/g7_$1
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
E="$P/.t8_G7_$1_readers"; mkdir -p "$E"
for x in A B C; do cp "$S/$x/reader_$x.md" "$E/"; cp "$S/r3_reply_$x.md" "$P/.t8_G7_$1_round3_reader$x.md"; done
cp "$S/round2_run1.txt" "$S/merge_prompt.txt" "$E/"
cd "$U" && bash Kunlun_Run_Briefs/tools/close_checks.sh "02.1_G7_Unit_$1.md" ".t8_required_02.1_G7_$1.txt" "$U/Kunlun_Run_Briefs/step_2_amendment/T8_brief_02.1_G7_$1.md" ".t8_G7_$1_readers" run1
python3 -I Kunlun_Run_Briefs/tools/classify_misses.py "$E/checks_run1.txt" "$P/.t8_required_02.1_G7_$1.txt" "$E" "$P/.t8_G7_$1_round3_reader" /dev/null > "$E/miss_classes_run1.txt"
echo "miss classes:"; cut -c1-12 "$E/miss_classes_run1.txt" | sort | uniq -c; grep -v "^READERS" "$E/miss_classes_run1.txt"
echo "lines: merged $(wc -l < "$P/02.1_G7_Unit_$1.md") · A $(wc -l < "$E/reader_A.md") · B $(wc -l < "$E/reader_B.md") · C $(wc -l < "$E/reader_C.md")"
