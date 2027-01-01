# rendery zdjęć ludzi -> odbitki (czarno-białe, sepia) i kadr telewizyjny, do /tmp/bl/tex/w_*.png
import cv2, numpy as np
F='/tmp/mh/foto/'; T='/tmp/bl/tex/'; rng=np.random.default_rng(3)
def odb(n,cien,swiatlo,kon=1.15,ziarno=9,ram=.03):
    a=cv2.imread(F+n+'.png').astype(np.float32)/255; h,w=a.shape[:2]; g=a@np.array([.14,.5,.36],np.float32); lo,hi=np.percentile(g,1),np.percentile(g,99.3); g=np.clip((g-lo)/(hi-lo),0,1)**.82; g=np.clip((g-.5)*kon+.5,0,1)
    z=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),.9); g+=z*ziarno/255*1.6; y,x=np.mgrid[0:h,0:w]; g*=1-.28*(((x/w-.5)**2+(y/h-.5)**2)*2)**1.3; g=np.clip(g,0,1)[...,None]
    o=np.array(cien[::-1])*(1-g)+np.array(swiatlo[::-1])*g; b=int(ram*w); o=cv2.copyMakeBorder(o.astype(np.uint8),b,b,b,b,cv2.BORDER_CONSTANT,value=tuple(int(v*.97) for v in swiatlo[::-1])); cv2.imwrite(T+'w_f_'+n+'.png',o)
odb('jezioro',(34,26,20),(240,226,198)); odb('sama',(26,24,24),(232,226,214)); odb('razem',(24,24,26),(234,230,222)); odb('slub',(36,26,20),(244,232,208),1.1); odb('uscisk',(22,22,24),(236,232,224))
a=cv2.resize(cv2.imread(F+'tv.png'),(1100,820)); h,w=a.shape[:2]; p=cv2.imread(T+'w_pasek.png',-1); p=cv2.resize(p,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); al=p[...,3:]/255; a=(a*(1-al)+p[...,:3]*al).astype(np.float32)
q=cv2.imread(T+'n_pam.png',-1); qw=int(w*.24); q=cv2.resize(q,(qw,int(qw*q.shape[0]/q.shape[1])),interpolation=cv2.INTER_AREA).astype(np.float32); Y,X=int(h*.05),int(w*.72); A_=q[...,3:]/255*.9; a[Y:Y+q.shape[0],X:X+qw]=a[Y:Y+q.shape[0],X:X+qw]*(1-A_)+235*A_   # znak firmy w rogu ekranu
r=max(1,w//500); a[...,2]=np.roll(a[...,2],r,1); a[...,0]=np.roll(a[...,0],-r,1); a=cv2.resize(a,(1100,820)); a=cv2.GaussianBlur(a,(0,0),.9); y=np.arange(820)[:,None,None]; a*=.80+.26*np.sin(y*2*np.pi/4)**2; a+=rng.normal(0,7,a.shape[:2])[...,None]; cv2.imwrite(T+'w_tv.png',np.clip(a*1.08,0,255).astype(np.uint8))
# obraz nad sejfem: pociągnięcia pędzla i płótno zamiast gładkiej ilustracji
a=cv2.resize(cv2.imread(T+'n_pejzaz.png'),(1250,1000)).astype(np.float32); H,W=1000,1250
N=lambda s,k:cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),s[0],sigmaY=s[1])*k
def nn(s,k): q=N(s,1); return q/q.std()*k
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); a=cv2.remap(a,xx+nn((9,9),5),yy+nn((14,5),3),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); a+=nn((16,2.6),7)[...,None]+np.stack([nn((20,6),5) for _ in range(3)],-1)+nn((6,1.6),4)[...,None]; a=cv2.medianBlur(np.clip(a,0,255).astype(np.uint8),5).astype(np.float32); a*=.95+.05*(np.sin(xx*1.6)*np.sin(yy*1.6))[...,None]; cv2.imwrite(T+'w_morze.png',np.clip(a*.9,0,255).astype(np.uint8))
