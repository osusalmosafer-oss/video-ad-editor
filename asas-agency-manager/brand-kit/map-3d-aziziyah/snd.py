import subprocess,json,numpy as np
SR=48000;D=11.0;N=int(D*SR);A=np.zeros((N,2),np.float32);R='../real/'
src=open('../real/rsnds.py').read();i=src.index("rd=lambda");j=src.index("AMB=loop(");exec(src[i:j])
one=pk(tk[max(0,int(np.argmax(np.abs(tk[:SR,0]))-.004*SR)):][:int(.07*SR)]*np.linspace(1,0,int(.07*SR))[:,None])
i=src.index("def sub(");j=src.index("SB,RS=");exec(src[i:j]);SB=sub();CR=im[int(2.08*SR):int(2.7*SR)]*np.linspace(1,0,int(2.7*SR)-int(2.08*SR))[:,None]
t=np.arange(N)/SR;AMB=loop(np.concatenate([h1,h2]),N)*np.interp(t,[0,2,3.5,D],[1,.9,0,0])[:,None]
# هواء الطيران: ضجيج مرشح تتغير قوته مع سرعة الكاميرا
r=np.random.default_rng(1).normal(0,1,(N,2));k=np.fft.rfftfreq(N,1/SR);F=np.fft.rfft(r,axis=0);F*=((k>90)*(1/(1+(k/420)**2)))[:,None];W=np.fft.irfft(F,N,axis=0);W=W/np.abs(W).max()*np.interp(t,[0,1.6,3.2,5.8,7.2,8.2,10,D],[.05,.12,.42,.46,.38,.12,.08,0])[:,None]
add(full(1.93,4.8,1.3),0,.42);add(wh,0,.45);add(SB,.03,.55)
add(rise(1.0),1.35,.3);add(wh,2.15,.6,.3);add(SB,2.35,.62);add(full(2.05,4.5,1.5),2.3,.4)
add(one,.38,.5);add(full(2.08,2.6,.4),.4,.3);add(one,5.25,.6);add(full(2.05,3.2,.8),5.25,.4);add(SB,5.25,.45)
add(rise(.8),7.0,.3);add(wh,7.65,.55,-.3);add(full(2.02,5.2,1.6),7.85,.5);add(SB,7.85,.66)
add(rise(.9),9.55,.32);add(SB,10.45,.6);add(CR,10.45,.35)
A=A*1.8+AMB*.5+W*.6;A[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-framerate','60','-i','fr/%05d.jpg','-f','f32le','-ar','48000','-ac','2','-i','-','-frames:v','660','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,unsharp=3:3:0.3','-c:v','libx264','-crf','15','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-af','alimiter=limit=0.78:level=0','-c:a','aac','-b:a','256k','-movflags','+faststart','aziziyah-3d-map.mp4'],input=A.astype(np.float32).tobytes(),check=True)
