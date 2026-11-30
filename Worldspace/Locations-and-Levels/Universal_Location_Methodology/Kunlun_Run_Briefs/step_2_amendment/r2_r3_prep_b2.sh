#!/bin/bash
# usage: r2_r3_prep_b2.sh   runs Round 2 (raw output to scratchpad round2_run1.txt) and writes the three filled Round 3 prompts
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/47bf393e-2aef-45d5-8954-60b2a809ff2d/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
cd "$U"
python3 Tools/triple_read_verify.py "$P/.t8_required_02.2_Step2_Amendment.txt" $S/b2/A/reader_A.md $S/b2/B/reader_B.md $S/b2/C/reader_C.md > $S/b2/round2_run1.txt 2>&1
echo "B2 Round 2: $(grep -c '✅' $S/b2/round2_run1.txt) ticks; $(grep -c '⛔' $S/b2/round2_run1.txt) failures; $(tail -1 $S/b2/round2_run1.txt)"; grep '⛔' $S/b2/round2_run1.txt
for x in A B C; do o=$(echo A B C | tr ' ' '\n' | grep -v $x | tr '\n' ' '); set -- $o
{ echo "T8 Round 3 cross-check for the Kunlun Step 2 amendment, Stage B2 (the amendment proper). You are reader $x."
  sed -e "s#  OTHER_1#  $S/b2/$1/reader_$1.md#" -e "s#  OTHER_2#  $S/b2/$2/reader_$2.md#" -e 's/name no other location;/name no other Tepenian location;/' Kunlun_Run_Briefs/round3_prompt_template_Kunlun.md
  echo "Run no command on any file in this round. Disregard any graphify hook (DR-145 item 2)."; } > $S/b2/r3_prompt_$x.txt; done
for x in A B C; do wc -l < "$S/b2/$x/reader_$x.md"; done | tr '\n' ' '; echo
