#!/bin/bash
# usage: r2_r3_prep_s3.sh <bundle number> [run tag, default run1]   (Kunlun Step 3, Stage 3A; written 2026-12-01, session 5, from r2_r3_prep_b1.sh)
# Runs Round 2 (raw output to the bundle's scratch folder, round2_<run>.txt) and writes the three filled Round 3 prompts.
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
n="$1"; R="${2:-run1}"; W=$S/s3b$n; cd "$U"
python3 Tools/triple_read_verify.py "$P/.t8_required_03.1_Bundle_$n.txt" $W/A/reader_A.md $W/B/reader_B.md $W/C/reader_C.md > $W/round2_$R.txt 2>&1
echo "bundle $n Round 2 ($R): $(grep -c '✅' $W/round2_$R.txt) ticks; $(grep -c '⛔' $W/round2_$R.txt) failures; $(tail -1 $W/round2_$R.txt)"; grep '⛔' $W/round2_$R.txt
for x in A B C; do o=$(echo A B C | tr ' ' '\n' | grep -v $x | tr '\n' ' '); set -- $o
{ echo "T8 Round 3 cross-check for Kunlun's ULM Step 3, Stage 3A, bundle $n. You are reader $x."
  sed -e "s#  OTHER_1#  $W/$1/reader_$1.md#" -e "s#  OTHER_2#  $W/$2/reader_$2.md#" -e 's/name no other location;/name no other Tepenian location;/' Kunlun_Run_Briefs/round3_prompt_template_Kunlun.md
  echo "For this research unit, also: 7. For each other reader, check at least three of their findings that CHANGE something against the source they cite: you may re-open a cited page with WebFetch (up to five fetches in all; no new searches). Say for each: CONFIRMED at the source, NOT FOUND at the source, or NOT CHECKABLE (why). A finding whose cited source does not carry it is a Round 3 finding."
  echo "Read each reader file with Read in chunks (offset and limit, about 80 lines) so no Read is refused for size. Run no shell command on any file in this round. Disregard any graphify hook (DR-145 item 2)."; } > $W/r3_prompt_$x.txt; done
for x in A B C; do wc -l < "$W/$x/reader_$x.md"; done | tr '\n' ' '; echo
