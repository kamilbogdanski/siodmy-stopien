# kadry czołówki -> obie wersje gry: obraz, wersja po zmianie światła i mapa głębi (Depth Anything V2 Small)
import cv2,numpy as np,torch,os,sys
from PIL import Image
from transformers import pipeline
torch.set_num_threads(2);D=pipeline('depth-estimation','depth-anything/Depth-Anything-V2-Small-hf');K='/root/w/nowe/'
ma='/tmp/wan/we/'
im=cv2.imread('/tmp/zi/wy/k_twarz_0.6_1.png');cv2.imwrite(ma+'twarz.png',im)
def zapisz(n,a,w=1600,h=900,q=90):
    a=Image.fromarray(a[...,::-1].clip(0,255).astype(np.uint8)) if a.ndim==3 else Image.fromarray(a.clip(0,255).astype(np.uint8))
    a=a.resize((w,h),Image.LANCZOS)
    for p in('grafika/film/','przegladarka/grafika/film/'): a.save(K+p+n+'.webp',quality=q if 'prz' not in p else q-8,method=6)
def kadr(a): h,w=a.shape[:2];H=round(w*9/16);d=H-h;return cv2.copyMakeBorder(a,d//2,d-d//2,0,0,cv2.BORDER_REFLECT)   # 1280x704 -> 16:9
for n in sys.argv[1:] or ['miasto','tuby','budka','klatka','kreda','biuro','twarz']:
    a=kadr(cv2.imread(ma+n+'.png'));d=np.asarray(D(Image.fromarray(a[...,::-1]))['predicted_depth'].float()).squeeze();d=cv2.resize(d,(800,450));d=(d-d.min())/(d.max()-d.min());d=cv2.GaussianBlur(cv2.dilate(d,np.ones((5,5))),(0,0),3)
    zapisz(n+'_z',d*255,800,450);f=a.astype(np.float32);print(n,flush=True)
    if n=='twarz':
        zapisz('t_cien',f);Y,X=np.mgrid[:720,:1280];dz=cv2.resize(d,(1280,720))[...,None];r=np.hypot((X-235)/430,(Y-640)/520);s=np.exp(-r**2*1.5)[...,None]*np.clip((dz-.35)*3,0,1);l=f/255;e=l**.72*np.float32([.42,.72,1.15])*s*2.6;zapisz('t_swiatlo',(1-(1-l)*(1-np.clip(e,0,.97)))*255)
    else: zapisz(n,f)
    if n=='klatka':
        g=f.mean(2,keepdims=True);okno=np.clip((f.min(2,keepdims=True)-95)/80,0,1);okno[:,420:]=0;c=(g*.5+f*.5)*np.float32([.2,.15,.1]);zapisz('ciemno',c*(1-okno)+f*.62*okno)
