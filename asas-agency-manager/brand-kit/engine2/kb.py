# kb.py img out.mp4 dur z0 z1 [cx cy] : حركة كاميرا ناعمة على صورة (كسور البكسل)
import sys,cv2,numpy as np,subprocess
im=cv2.imread(sys.argv[1]);o=sys.argv[2];d,z0,z1=map(float,sys.argv[3:6]);cx,cy=(float(sys.argv[6]),float(sys.argv[7])) if len(sys.argv)>7 else (540,960);N=round(d*60)
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -crf 11 -preset veryfast -pix_fmt yuv420p {o}'.split(),stdin=subprocess.PIPE)
for i in range(N):
    z=z0+(z1-z0)*i/N;p.stdin.write(cv2.warpAffine(im,np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).tobytes())
p.stdin.close();p.wait()
