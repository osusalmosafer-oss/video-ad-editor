import sys;sys.argv=['x','0'];import cv2,numpy as np
src=open('har.py').read().split("if __name__=='__main__'")[0];exec(src)
f=cv2.imread('kb2.png').astype(np.float32);f=np.roll(f,-60,0);b=cv2.resize(cv2.GaussianBlur(cv2.resize(f,(540,960)),(0,0),2.2),(W,H))*.92
im=page('home',20);phone(b,im,.9,1,1.0);b=np.roll(b,0,0);cv2.imwrite('covbg.png',np.clip(b,0,255))
