# resnd.sh NN : يعيد الصوت والغلاف فقط بدون إخراج الصورة
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad/f$1; cp raw.mp4 v.mp4; cp ../kit/snd4.py snd.py; python3 snd.py; rm -f v.mp4 mix.f32; cd ..; bash cov.sh f$1/raw.mp4 f$1/cover.png f$1/$1.mp4 >/dev/null
