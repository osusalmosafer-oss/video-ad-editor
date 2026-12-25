python3 ram2.py a 44 & python3 ram2.py rest & wait
printf "file 'rw_44.mp4'\nfile 'rw_rest.mp4'\n" > rw.txt; ffmpeg -v error -y -f concat -safe 0 -i rw.txt -c copy rw_44f.mp4; python3 mixr2.py 44; ffprobe -v error -show_entries stream=nb_frames,duration -of csv ramadan-44-sync.mp4
