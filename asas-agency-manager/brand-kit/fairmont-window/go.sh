for r in "0 442 a" "442 884 b" "884 1326 c" "1326 1767 d"; do set -- $r; python3 fm.py $1 $2 p_$3.mp4 & done; wait
for p in a b c d; do echo "file 'p_$p.mp4'"; done > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy v.mp4 && python3 snd.py && ffprobe -v error -show_entries stream=nb_frames,duration -of csv fairmont.mp4
