import cv2,numpy as np,subprocess as sp
c=['ffmpeg','-v','error','-i','up/107.mp4','-ss','17.4','-t','1.5','-i','up/104.mp4','-filter_complex','[0:v]crop=930:1653:150:60,scale=1080:1920:flags=lanczos,fps=30,setsar=1,split[a][b];[a]trim=0:4.5,setpts=PTS-STARTPTS[a1];[b]trim=6.0,setpts=PTS-STARTPTS[b1];[1:v]fps=30,setsar=1,scale=1080:1920,trim=0:1.5,setpts=PTS-STARTPTS[m];[a1][m][b1]concat=n=3:v=1[v]','-map','[v]','-f','rawvideo','-pix_fmt','bgr24','-']
p=sp.Popen(c,stdout=sp.PIPE,stdin=sp.DEVNULL)
o=sp.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -i up/107.mp4 -map 0:v -map 1:a -c:a copy -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 rj/raw/107b.mp4'.split(),stdin=sp.PIPE)
K=[(6.9,440,1190),(7.1,458,1230),(7.39,480,1403),(7.67,552,1577),(8.5,550,1575),(8.8,545,1577),(9.1,533,1577),(9.9,515,1577)];T=[k[0] for k in K]
Y,X=np.mgrid[0:1920,0:1080].astype(np.float32);n=0
while True:
    b=p.stdout.read(1080*1920*3)
    if len(b)<1080*1920*3:break
    f=np.frombuffer(b,np.uint8).reshape(1920,1080,3);t=n/30
    if t>=6.95:
        x,y=np.interp(t,T,[k[1] for k in K]),np.interp(t,T,[k[2] for k in K]);r=75 if t>7.55 else 62
        m=np.clip(1.7-1.3*np.hypot((X-x)/r,(Y-y)/r),0,1)[...,None];f=(f*(1-m)+cv2.GaussianBlur(f,(0,0),15)*m).astype(np.uint8)
    o.stdin.write(f.tobytes());n+=1
o.stdin.close();o.wait();print(n)
