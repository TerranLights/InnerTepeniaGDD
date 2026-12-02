#!/bin/bash
# usage: r2_p10b.sh <10B part 1|A|2> [run tag]   (Kunlun Phase 10, Stage 10B; 2026-12-02 from the 10A script; 2026-12-01, from r2_r3_prep_phase.sh)
# Runs Round 2 (raw output to the bundle's scratch folder, round2_<run>.txt) and writes the three filled Round 3 prompts.
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
n="$1"; R="${2:-run1}"; W=$S/p10b$n; cd "$U"
python3 Tools/triple_read_verify.py "$P/.t8_required_04_Phase_10B$n.txt" $W/A/reader_A.md $W/B/reader_B.md $W/C/reader_C.md > $W/round2_$R.txt 2>&1
echo "10B-$n Round 2 ($R): $(grep -c '✅' $W/round2_$R.txt) ticks; $(grep -c '⛔' $W/round2_$R.txt) failures; $(tail -1 $W/round2_$R.txt)"; grep '⛔' $W/round2_$R.txt
for x in A B C; do o=$(echo A B C | tr ' ' '\n' | grep -v $x | tr '\n' ' '); set -- $o
{ echo "T8 Round 3 cross-check for Kunlun's ULM Phase 10, Stage 10B-$n. You are reader $x."
  sed -e "s#  OTHER_1#  $W/$1/reader_$1.md#" -e "s#  OTHER_2#  $W/$2/reader_$2.md#" -e 's/name no other location;/name no other Tepenian location;/' Kunlun_Run_Briefs/round3_prompt_template_Kunlun.md
  echo "Read each reader file with Read in chunks (offset and limit, about 80 lines) so no Read is refused for size. Run no shell command on any file in this round, and no web search or fetch. You may re-open a listed file inside its admitted span to check a claim. Say also whether any reader wrote a form the brief holds back (a faith, holiday, death rite, government or justice form, a named dish, song, garment style, game or slang word, a symbol, an invented person name, or a sub-location) or rested a candidate on the real station's operator or history. Disregard any graphify hook (DR-145 item 2)."; } > $W/r3_prompt_$x.txt; done
for x in A B C; do wc -l < "$W/$x/reader_$x.md"; done | tr '\n' ' '; echo
