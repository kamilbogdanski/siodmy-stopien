# zbliżenie reklamy PAMIĘĆ: prawdziwa twarz w miejscu sylwetki, tytuł i tekst zostają z renderu
import cv2,numpy as np,subprocess
from PIL import Image
K='/root/w/nowe/'
im=np.asarray(Image.open('/tmp/rek0.webp').convert('RGB'))[...,::-1].astype(np.float32);s=860/700
a=cv2.imread('/tmp/zi/wy/a_pam_1_1.png').astype(np.float32);g=a.mean(2);g=np.clip((g-np.percentile(g,2))/(np.percentile(g,99.5)-np.percentile(g,2)),0,1)[...,None]
lo=np.float32([70,58,4]);mi=np.float32([190,172,24]);hi=np.float32([250,250,226]);f=np.where(g<.5,lo+(mi-lo)*g*2,mi+(hi-mi)*(g*2-1))
r=np.random.default_rng(4)
for q in range(90,860,24):
    if r.random()<.45: h=int(r.integers(2,6));f[q:q+h]=np.roll(f[q:q+h],int(r.integers(-20,21)),1)*1.1+10
Q=lambda p:np.float32([[x*s,y*s] for x,y in p])
M=cv2.getPerspectiveTransform(np.float32([[0,0],[768,0],[768,760],[0,760]]),Q([(153,140),(545,148),(542,475),(156,484)]));k=cv2.warpPerspective(f[:760],M,im.shape[1::-1],flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
q=np.zeros(im.shape[:2],np.float32);cv2.fillPoly(q,[np.int32(Q([(154,60),(545,74),(541,615),(158,636)]))],1);q=cv2.GaussianBlur(q,(0,0),.8);Y=np.arange(860)[:,None]/s;m=q*np.clip((Y-150)/34,0,1)*np.clip((462-Y)/22,0,1);m=(m*m*(3-2*m))[...,None]
kr=cv2.GaussianBlur(im,(0,0),1);kr=np.clip(im-cv2.GaussianBlur(im,(0,0),5),0,40)*.6   # krople na szybie
o=im*(1-m)+(k*.9+kr*0)*m;o=Image.fromarray(o.clip(0,255).astype(np.uint8)[...,::-1]);o.save(K+'warsztat/rendery/dowody/reklama.png')
for p in('','przegladarka/'):
    z=K+p+'grafika/dowody/reklama.webp';o.resize(Image.open(z).size,Image.LANCZOS).save(z,quality=90,method=6)
o.save('/tmp/b.png')
