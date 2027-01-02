# poprawki kadrów czołówki: czytelny neon PAMIĘĆ, prawdziwa twarz na reklamie, czysta tabliczka z nazwą ulicy
import numpy as np,cv2,sys,os
from PIL import Image,ImageDraw,ImageFont
Z='/tmp/zi/wy/';O='/tmp/wan/we/';rd=lambda n:cv2.imread(Z+f'k_{n}_0.6_1.png').astype(np.float32)
def wklej(im,t,q,a=None,dodaj=False):
    h,w=t.shape[:2];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(q));k=cv2.warpPerspective(t,M,im.shape[1::-1],flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.ones((h,w),np.float32) if a is None else a,M,im.shape[1::-1],flags=cv2.INTER_AREA);m=cv2.GaussianBlur(m,(0,0),.8)[...,None]
    return im+k*m if dodaj else im*(1-m)+k*m
for n in sys.argv[1:]:
    im=rd(n)
    if n=='tuby':
        t=cv2.imread('/tmp/bl/tex/n_pam.png',-1).astype(np.float32);t=(t[...,3] if t.shape[2]==4 else t.max(2))/255;ys,xs=np.where(t>.3);t=t[ys.min()-10:ys.max()+10,xs.min()-10:xs.max()+10]
        b=im[104:180,500:778];x=cv2.GaussianBlur(im,(0,0),25);m=np.zeros(im.shape[:2],np.float32);m[104:181,502:777]=1;m=cv2.GaussianBlur(m,(0,0),2)[...,None];im=im*(1-m)+(x*np.float32([.5,.44,.26]))*m
        L=cv2.warpPerspective(t,cv2.getPerspectiveTransform(np.float32([[0,0],[t.shape[1],0],[t.shape[1],t.shape[0]],[0,t.shape[0]]]),np.float32([[515,108],[765,108],[765,178],[515,178]])),(1280,704),flags=cv2.INTER_AREA)
        g=cv2.GaussianBlur(L,(0,0),4)[...,None]*np.float32([190,180,70])*.9+cv2.GaussianBlur(L,(0,0),14)[...,None]*np.float32([170,160,40])*.9;im=im+g;im=im*(1-L[...,None])+np.float32([250,252,232])*L[...,None]
    if n=='budka':
        t=cv2.imread('/tmp/bl/tex/n_neon1.png',-1).astype(np.float32);t=(t[...,3] if t.shape[2]==4 else t.max(2))/255;ys,xs=np.where(t>.3);t=t[ys.min():ys.max()+1,xs.min():xs.max()+1];r=t.shape[0]/t.shape[1];print('neon',t.shape)
        m=(cv2.GaussianBlur(im,(0,0),1).min(2)>105).astype(np.uint8);m[:,290:]=0;m[148:]=0;m=cv2.dilate(m,np.ones((23,23)));Y,X=np.mgrid[:704,:1280];m[Y>188-X*.1416-17]=0;x=cv2.inpaint(im.clip(0,255).astype(np.uint8),m,9,cv2.INPAINT_TELEA).astype(np.float32);x=cv2.GaussianBlur(x,(0,0),7);q=cv2.GaussianBlur(m.astype(np.float32),(0,0),4)[...,None];x=x*np.float32([.72,.66,.5]);im=im*(1-q)+x*q
        w=560;h=w*r;L=cv2.warpPerspective(t,cv2.getPerspectiveTransform(np.float32([[0,0],[t.shape[1],0],[t.shape[1],t.shape[0]],[0,t.shape[0]]]),np.float32([[285-w,70],[285,10],[285,4+h],[285-w,64+h]])),(1280,704),flags=cv2.INTER_AREA);L=cv2.GaussianBlur(L,(0,0),.8)
        im=im+cv2.GaussianBlur(L,(0,0),4)[...,None]*np.float32([200,210,90])*.8+cv2.GaussianBlur(L,(0,0),16)[...,None]*np.float32([150,160,50])*.8;im=im*(1-L[...,None])+np.float32([244,255,236])*L[...,None]
    if n=='biuro':
        t=cv2.imread('/tmp/bl/tex/n_ad.png')[...,:3].astype(np.float32);t=t*np.float32([.17,.15,.12])+3;t*=np.linspace(.7,1.25,t.shape[1])[None,:,None];im=wklej(im,t,[[133,54],[322,54],[319,338],[128,336]]);im+=np.random.default_rng(1).normal(0,1.2,im.shape[:2])[...,None]
    if n=='klatka':
        m=np.zeros(im.shape[:2],np.uint8);m[317:380,996:1078]=1;m[355:386,1148:1196]=1;im=cv2.inpaint(im.astype(np.uint8),m,7,cv2.INPAINT_TELEA).astype(np.float32);im+=(np.random.default_rng(1).normal(0,2.5,m.shape)*m)[...,None]
    if n=='miasto':
        t=cv2.imread('/tmp/bl/tex/n_ad.png')[...,:3].astype(np.float32);t=255-(255-t)*.92;im=wklej(im,t,[[456,257],[632,263],[631,537],[451,534]]);q=np.zeros(im.shape[:2],np.float32);cv2.fillPoly(q,[np.int32([[456,257],[632,263],[631,537],[451,534]])],1);im+=cv2.GaussianBlur(q,(0,0),22)[...,None]*np.float32([26,24,8])
        p=Image.new('RGB',(560,170),(96,52,34));d=ImageDraw.Draw(p);d.rectangle((8,8,551,161),outline=(225,215,205),width=5);f=ImageFont.truetype('/tmp/czc.ttf',84);w=d.textlength('NADBRZEŻNA',font=f);f=ImageFont.truetype('/tmp/czc.ttf',int(84*480/w));d.text((280,88),'NADBRZEŻNA',font=f,fill=(228,220,212),anchor='mm')
        im=wklej(im,np.asarray(p).astype(np.float32)*.62,[[38,18],[177,37],[177,78],[38,63]])
    cv2.imwrite(O+n+'.png',im.clip(0,255).astype(np.uint8))
