# remix.sh NN… : يعيد تركيب الصوت فقط بدون إعادة إخراج الصورة
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
for f in $*; do cp kit/snd3.py f$f/snd.py; mv f$f/raw.mp4 f$f/v.mp4; (cd f$f && python3 snd.py && [ -s raw.mp4 ]) && rm -f f$f/v.mp4 f$f/mix.f32 && bash cov.sh f$f/raw.mp4 f$f/cover.png f$f/$f.mp4 >/dev/null && echo "remix $f ok" || { [ -s f$f/raw.mp4 ] || mv f$f/v.mp4 f$f/raw.mp4; echo "remix $f FAIL"; }; done
