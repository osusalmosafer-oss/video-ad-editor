# zin.py in out ss dur z1 speed : يحوّل لقطة رجوع إلى تقدّم بتكبير تدريجي ناعم، بلا عكس الزمن (حتى ما يمشي الناس للخلف)
import sys,subprocess,cv2,numpy as np
i,o,ss,d,z,sp=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:7])
r=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.2f}','-t',f'{d:.2f}','-i',i,'-an','-vf',f'setpts=(PTS-STARTPTS)/{sp},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=60','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
F=np.frombuffer(r,np.uint8).reshape(-1,1920,1080,3);n=len(F)
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p'.split()+[o],stdin=subprocess.PIPE)
for k,f in enumerate(F):
    s=1+(z-1)*(k/n)**1.35;cx,cy=540,760;M=np.float32([[s,0,cx-s*cx],[0,s,cy-s*cy]]);p.stdin.write(cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).tobytes())
p.stdin.close();p.wait();print(n/60)
