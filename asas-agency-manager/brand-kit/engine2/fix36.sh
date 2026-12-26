cd /tmp/claude-0/-home-user-video-ad-editor/b83edbaa-5c4f-52bb-9e3a-37a0f403f8a9/scratchpad; rm -f f36/ready
xargs -P 3 -L 1 bash kit/cut.sh < kit/fix36.txt
ffmpeg -v error -y -ss 16.2 -i n8/raw/04.mp4 -frames:v 1 -vf "scale=2160:3840:flags=lanczos,unsharp=7:7:0.6" kit/s78.png
ffmpeg -v error -y -loop 1 -framerate 60 -t 4.1 -i kit/s78.png -vf "zoompan=z='1.0+0.0009*on':x='(iw-iw/zoom)*.4':y='(ih-ih/zoom)*.45':d=1:s=1080x1920:fps=60,setsar=1" -c:v libx264 -crf 13 -preset veryfast -pix_fmt yuv420p f36/cl/g78.mp4
for c in g72 g75 g78 sv; do python3 kit/faceblur.py f36/cl/$c.mp4 f36/cl/t.mp4 .45 && mv f36/cl/t.mp4 f36/cl/$c.mp4; done
ffmpeg -v error -y -ss 1.5 -i f36/cl/g72.mp4 -frames:v 1 f36/cv.png; node kit/cover.js f36 'باب الحرم' 'وين يوديك؟' 196 140; cp kit/snd3.py f36/snd.py; bash kit/go.sh 36
