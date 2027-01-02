# الإخراج: يبدأ بالسؤال وينتهي بالجواب عند 18 ثانية، بلا لقطة ختام
cd /tmp/claude-0/s/416931145637/scratchpad; n=fanadeq-hawl-alharam; F=d4/185-$n.mp4; cp f185/st/00120.png f185/cov0.png
rm -f f185/ready f185/bad; bash kit/make.sh 185 >/dev/null 2>&1; ls f185/ready f185/bad 2>/dev/null
ffmpeg -nostdin -v error -y -i f185/raw.mp4 -t 17.9 -c copy f185/rawt.mp4
bash cov.sh f185/rawt.mp4 f185/cov0.png f185/185.mp4; cp f185/185.mp4 $F
L=$(ffmpeg -nostdin -i $F -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(${LU:--18}-($L),2))"); echo lufs $L gain $G
ffmpeg -nostdin -v error -y -i $F -t 18 -c:v libx264 -b:v 11M -maxrate 16M -bufsize 24M -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af "volume=${G}dB,alimiter=limit=0.89:level=false" -c:a aac -b:a 192k -movflags +faststart f185/n.mp4 && mv f185/n.mp4 $F
ls -la $F; timeout 100 python3 ck.py 185; echo DONE
# الصوت: جو ساحات الحرم الحقيقي من تصوير المالك (up/119)، بلا كلام ولا ضرب
bash aer/amb185.sh
