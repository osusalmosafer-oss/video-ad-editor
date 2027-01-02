# الإخراج: الغلاف هو الصورة نفسها بكل الأسماء
cd /tmp/claude-0/s/416931145637/scratchpad; n=fanadeq-hawl-alharam; F=d4/185-$n.mp4; cp f185/st/00072.png f185/cov0.png
rm -f f185/ready f185/bad; bash kit/make.sh 185 >/dev/null 2>&1; ls f185/ready f185/bad 2>/dev/null
cp f185/cov0.png f185/cover.png; bash cov.sh f185/raw.mp4 f185/cover.png f185/185.mp4; bash kit/chkf.sh 185 $n 2>/dev/null || bash chkf.sh 185 $n
L=$(ffmpeg -nostdin -i $F -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(-13.7-($L),2))"); echo lufs $L gain $G
ffmpeg -nostdin -v error -y -i $F -c:v libx264 -b:v 11M -maxrate 16M -bufsize 24M -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af "volume=${G}dB,alimiter=limit=0.89:level=false" -c:a aac -b:a 192k -movflags +faststart f185/n.mp4 && mv f185/n.mp4 $F
ls -la $F; timeout 100 python3 ck.py 185; echo DONE
