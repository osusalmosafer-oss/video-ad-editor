export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome; cd ../mja; R(){ node motion/render.js rwd range $1 $2 --workers 1 --no-encode </dev/null >/dev/null 2>&1; }
cd ../mja; R 40.3 41.7 & R 41.7 43.1 & R 43.1 44.5 & R 44.5 45.8 & wait; ls ../mja/rwd/renders/frames | wc -l
cd ../real; python3 rwdp.py 2404 2748 h/nd2.mp4 & wait
printf "file 'ns_a0.mp4'\nfile 'ns_b.mp4'\nfile 'ns_c.mp4'\nfile 'nd1.mp4'\nfile 'nd2.mp4'\n" > h/nsm.txt; ffmpeg -v error -y -f concat -safe 0 -i h/nsm.txt -c copy h/rwds.mp4 && python3 rsndm.py; ffprobe -v error -show_entries stream=nb_frames,duration -of csv rawdah-madinah.mp4; echo DONE
