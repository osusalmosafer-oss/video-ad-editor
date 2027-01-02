# الصورة الثابتة: Saudipics (CC BY-SA 4.0)، قص بلا تكبير، والسماء ممدودة لفوق بلونها
import cv2,numpy as np
i=cv2.imread('ph/k1.jpg').astype(np.float32);S=.4337;X0=640;Y0=600;w=int(1080/S)
a=i[:,X0:X0+w];h=round(a.shape[0]*S);a=cv2.resize(a,(1080,h),interpolation=cv2.INTER_AREA)
b=cv2.GaussianBlur(a,(0,0),1.1);a=np.clip(a+.55*(a-b),0,255)
# إزالة الضباب: تباين أعلى ولون أدفى للمباني
g=np.clip(a/255,0,1);lum=g.mean(2,keepdims=True);g=lum+(g-lum)*1.45;g=np.clip((g-.07)/.84,0,1);c=g*g*(3-2*g);g=.62*g+.38*c
o=np.zeros((1920,1080,3),np.float32);top=g[:60].mean((0,1));o[:Y0]=top
n=min(h,1920-Y0);o[Y0:Y0+n]=g[:n]
m=np.clip((np.arange(1920)-Y0)/120,0,1)[:,None,None];o=o*m+top*(1-m)
# سماء زرقاء متدرجة فوق الأفق فقط
hz=Y0+385*2.3826*S;y=np.arange(1920)[:,None,None];k=np.clip((hz-20-y)/(hz-250),0,1)**.8
sky=np.array([235,178,112],np.float32)/255
blue=np.clip((o[...,0:1]*1.0-o[...,2:3]*.72)*4-.15,0,1);mask=(o.mean(2,keepdims=True)>.62).astype(np.float32);mask=cv2.GaussianBlur(mask,(0,0),1.5)[...,None]
o=o*(1-.8*k*mask)+sky*(.8*k*mask)
# أسفل الصورة يذوب في الكحلي
e=np.clip((y-(Y0+h-190))/190,0,1);navy=np.array([73,36,31],np.float32)/255;o=o*(1-e)+navy*.75*e
rng=np.random.default_rng(1);o+=rng.normal(0,1.1/255,o.shape[:2])[...,None]
cv2.imwrite('aer/bg185.png',np.clip(o*255,0,255).astype(np.uint8));print(h)
