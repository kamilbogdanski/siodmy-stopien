# prawdziwe twarze na reklamie PAMIĘĆ i listach gończych (zamiast sylwetek)
import cv2,numpy as np
T='/tmp/bl/tex/';Z='/tmp/zi/wy/'
def napis(t): return t
a=cv2.imread(Z+'a_pam_1_1.png').astype(np.float32);s=cv2.imread('/root/w/nowe/warsztat/blender/tekstury/n_ad.png')[...,:3].astype(np.float32);H,W=s.shape[:2]
k=max(W/a.shape[1],(H-170)/a.shape[0]);b=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);x=(b.shape[1]-W)//2;b=b[:H,x:x+W];c=np.zeros((H,W,3),np.float32);c[H-b.shape[0]:]=b;c[:H-b.shape[0]]=cv2.GaussianBlur(b[:1],(61,1),20);g=c.mean(2);g=np.clip((g-np.percentile(g[200:],2))/(np.percentile(g[200:],99.3)-np.percentile(g[200:],2)),0,1)
y=np.linspace(0,1,H)[:,None,None];lo=np.float32([62,48,2]);mi=np.float32([196,178,20]);hi=np.float32([252,252,222]);o=np.where(g[...,None]<.5,lo+(mi-lo)*g[...,None]*2,mi+(hi-mi)*(g[...,None]*2-1));o=o*(.72+.5*y)
r=np.random.default_rng(4)
for q in range(330,1180,26):   # zakłócenia: wąskie pasy obrazu przesunięte w bok
    if r.random()<.5: h=int(r.integers(3,9));d=int(r.integers(-26,27));o[q:q+h]=np.roll(o[q:q+h],d,1)*1.12+12
m=(s[:190].min(2)>200).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),.8)[...,None];f=np.clip(1-np.arange(H)/300,0,1)[:,None,None];o=o*(1-f)+lo*.9*f;o[:190]=o[:190]*(1-m)+255*m
cv2.imwrite(T+'n_ad.png',o.clip(0,255).astype(np.uint8))
for n,z in(('szuk1','s_edek'),('szuk2','s_cichy')):
    p=cv2.imread('/root/w/nowe/warsztat/blender/tekstury/n_'+n+'.png')[...,:3].astype(np.float32);e=cv2.imread(Z+z+'_1_1.png',0).astype(np.float32);k=p.shape[1]/600*600/558
    x0,y0,x1,y1=90,150,510,610;w,h=420,460
    f=max(w/e.shape[1],h/e.shape[0]);e=cv2.resize(e,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);u=(e.shape[1]-w)//2;e=e[:h,u:u+w];e=np.clip((e-20)*1.12,0,255)/255;p[y0:y1,x0:x1]=np.float32([26,32,38])+e[...,None]*np.float32([160,180,186]);cv2.imwrite(T+'n_'+n+'.png',p.clip(0,255).astype(np.uint8))
