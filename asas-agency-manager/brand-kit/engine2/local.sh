# نسخ لقطات المالك محلياً بدل الروابط، مع إعادة المحاولة
cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad
for r in $(seq 1 200); do n=0; for p in $(cat kit/need.txt) */raw/*; do [ -L $p ] || continue; if timeout 240 cp -L $p kit/tmp.mp4 2>/dev/null && [ $(stat -c %s kit/tmp.mp4) = $(stat -Lc %s $p) ]; then rm $p; mv kit/tmp.mp4 $p; chmod 644 $p; else n=$((n+1)); fi; done; echo "$(date +%T) جولة $r باقي $n"; [ $n = 0 ] && break; sleep 20; done; echo ok > kit/local.done
