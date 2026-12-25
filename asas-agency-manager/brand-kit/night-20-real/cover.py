import cv2,numpy as np,subprocess,r
r.TK=np.load('trk.npy');g=r.shot(r.V(),0,1.0);g=g*np.interp(np.arange(1920),[0,700,1000,1500,1920],[.62,.66,1,.8,.5])[:,None,None];m=g.mean(2,keepdims=True);g=(m+(g-m)*1.35)*np.float32([1.25,1.02,.92]);cv2.imwrite('cbg.png',np.clip(g,0,255).astype(np.uint8))
