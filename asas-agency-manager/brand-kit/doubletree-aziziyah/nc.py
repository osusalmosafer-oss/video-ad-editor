# رفع دقة صور الفندق الحقيقية محلياً (Real-ESRGAN)، بلا خدمة خارجية
import sys,time,cv2,numpy as np,ncnn,glob
i=sys.argv[1];x0,x1=int(sys.argv[2]),int(sys.argv[3]);D=glob.glob('ov/lib/python3*/site-packages/realesrgan_ncnn_py/models')[0];n=ncnn.Net();n.opt.use_vulkan_compute=False;n.opt.num_threads=1;n.opt.use_fp16_packed=False;n.opt.use_fp16_storage=False;n.opt.use_fp16_arithmetic=False;n.opt.use_bf16_storage=False;n.load_param(D+'/realesrgan-x4plus.param');n.load_model(D+'/realesrgan-x4plus.bin')
im=cv2.cvtColor(cv2.imread(f'ph/{i}.jpg'),cv2.COLOR_BGR2RGB)[:,x0:x1];h,w=im.shape[:2];o=np.zeros((h*4,w*4,3),np.float32);T,P=96,8;pd=cv2.copyMakeBorder(im,P,P,P,P,cv2.BORDER_REFLECT);t=time.time()
for y in range(0,h,T):
    for x in range(0,w,T):
        a=pd[y:min(y+T,h)+2*P,x:min(x+T,w)+2*P].astype(np.float32)/255;e=n.create_extractor();buf=np.ascontiguousarray(a.transpose(2,0,1));mt=ncnn.Mat(buf).clone();e.input('data',mt);_,r=e.extract('output');r=np.array(r,copy=True).transpose(1,2,0);r=r[P*4:-P*4,P*4:-P*4];o[y*4:y*4+r.shape[0],x*4:x*4+r.shape[1]]=r
    print(i,y,round(time.time()-t),flush=True)
b=cv2.resize(im,(w*4,h*4),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255;o=o*.85+b*.15
cv2.imwrite(f'hi/{i}.png',cv2.cvtColor((np.clip(o,0,1)*255).astype(np.uint8),cv2.COLOR_RGB2BGR))
