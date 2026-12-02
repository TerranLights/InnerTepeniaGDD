#!/bin/bash
# usage: make_merge_prompt_s3.sh <bundle number> "<Round 2 header wording>"   writes the bundle's merge_prompt.txt (Kunlun Step 3, Stage 3A; 2026-12-01)
U="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Universal_Location_Methodology"
S=/tmp/claude-1000/-home-kuroskalacs-Documents-Doll-Fi-media-games-Inner-Tepenia-InnerTepeniaGDD/52a70fda-4e63-4f99-99f3-0136a25fa81b/scratchpad/t8
P="/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/City_Development_Passes/Mirny_Subnet/Kunlun"
n="$1"; r2="$2"; W=$S/s3b$n; B="$U/Kunlun_Run_Briefs/step_3"
sed -e "s#UNIT_NAME#Step 3, Stage 3A, bundle $n#" -e "s#BRIEF_PATH#$B/T8_brief_03.1_Step3_Bundle_$n.md#" -e "s#READER_A#$W/A/reader_A.md#" -e "s#READER_B#$W/B/reader_B.md#" -e "s#READER_C#$W/C/reader_C.md#" -e "s#R3_A#$W/r3_reply_A.md#" -e "s#R3_B#$W/r3_reply_B.md#" -e "s#R3_C#$W/r3_reply_C.md#" -e "s#LIST_PATH#$P/.t8_required_03.1_Bundle_$n.txt#" -e "s#OUTPUT_PATH#$P/03.1_Step3_Bundle_$n.md#" "$U/Kunlun_Run_Briefs/merge_brief_template_Kunlun.md" > $W/merge_prompt.txt
cat >> $W/merge_prompt.txt <<EON

Notes for this research unit (facts from the orchestrator, not new rules):
- This is a web-research unit. Do NOT search or fetch anything yourself; merge what the readers found. Write the file in the brief's §3 order (Canon opened; questions researched; search log; findings; what it causes; divergences, cautions and convergence; dead ends; open threads; documents wanted; sites that refused; HANDED FORWARD; questions, reserved findings, requests), then the "Found by / confirmed by" and "Splits settled" tables. Aim for 400 to 750 lines; compact tables.
- The search log keeps EVERY search string of all three readers, verbatim, each marked with its reader (A, B or C) and the reader's own number; group them by question; never shorten, merge or correct a search string (it is kept exactly as run, spelling included). Fetched pages likewise, with their dispositions.
- Findings: the same fact from two readers is one row, credited to both, with every source they cite. A fact's standing is VERIFIED only when two independent sources carry it (two readers citing the same page is one source); otherwise ONE SOURCE or UNVERIFIED, exactly as the evidence stands. Where readers disagree on a fact, give both with their sources and write the narrower reading as the finding (the merge rule), the split named.
- Round 3 section 7 (source checks): a finding another reader found NOT FOUND at its cited source is written UNVERIFIED with that note, unless a second source carries it.
- Keep every reader's "not used" sources, dead ends, open threads and documents wanted (union, deduplicated by URL).
- Reader files and replies are long: read each with Read in chunks (offset and limit, about 80 lines) so no Read is refused for size.
- Readers' self-reported process departures are recorded by the orchestrator; do not copy them, and do not copy PROOF blocks.
- Names: real-world places, stations and institutions are named freely as real-world facts; a real-world place whose name is also a Tepenian location's name is written only as the real-world place, marked "(real-world)". No Tepenian city other than Kunlun is named or compared. American English in all your own text; a quotation carrying a British form is rewritten unquoted (search strings and URLs are kept as written).
- Write the header's Round 2 line as "$r2" and its Round 3 line as "six CONSISTENT".
EON
grep -c "UNIT_NAME\|BRIEF_PATH\|READER_[ABC]\b\|R3_[ABC]\b\|LIST_PATH\|OUTPUT_PATH" $W/merge_prompt.txt
