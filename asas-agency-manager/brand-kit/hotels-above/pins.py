import cv2,math,json
n=2**19
def px(la,lo):return ((lo+180)/360*n-320127)*256,((1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n-230178)*256
W=px(21.4209,39.8212);S=px(21.4190,39.8258)
w=lambda u,v:(W[0]+u/.75-1050,W[1]+v/.75-1350);s=lambda u,v:(S[0]+u/.75-1200,S[1]+v/.75-850)
P={'raffles':s(722,690),'marwa':s(1045,700),'pullman':s(740,950),'hajar':s(1115,990),'fairmont':s(975,1150),'maqam':s(535,965),'qibla':s(1325,990),'safwah':s(1110,560),'mtowers':s(320,690),
'tawhid':w(1250,1040),'hsuites':w(900,1050),'hyatt':w(1030,1200),'conrad':w(1090,1460),'jumeirah':w(1130,1680),'marriott':w(225,265),'hconv':w(440,490),'address':w(92,780),'dtree':px(21.423225,39.817727),'anjum':px(21.424612,39.819791)}
json.dump(P,open('aer/pins.json','w'))
if __name__=='__main__':
    im=cv2.imread('aer/e19.png')
    for k,(x,y) in P.items():
        x,y=int(x),int(y);cv2.circle(im,(x,y),16,(0,0,255),-1);cv2.putText(im,k,(x+18,y+10),0,1.5,(0,0,0),9);cv2.putText(im,k,(x+18,y+10),0,1.5,(0,255,255),3)
    x,y=map(int,px(21.4238,39.8190));cv2.imwrite('aer/v1.jpg',cv2.resize(im[y-900:y+900,x-1000:x+1000],None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA))
    x,y=map(int,S);cv2.imwrite('aer/v2.jpg',cv2.resize(im[y-950:y+950,x-1600:x+1000],None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
