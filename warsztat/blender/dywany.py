# zdjęcia dywanów z Z-Image (d_*.png) -> tekstury n_d_*: prostuje do brzegów, okrągłemu robi przezroczyste tło; gotowe są w tekstury/
import cv2,numpy as np,sys
W=dict(d_m14=(1,1),d_willa=(40,27),d_biuro=(32,21),d_sadowa=(24,15),d_bar=(26,9.5))
for n in sys.argv[1:]:
    im=cv2.imread(f'/tmp/zi/wy/{n}_1_1.png')
    if n=='d_m14':
        m=(cv2.GaussianBlur(im,(0,0),3).max(2)>60).astype(np.uint8);x,y,w,h=cv2.boundingRect(max(cv2.findContours(m,0,1)[0],key=cv2.contourArea));k=cv2.resize(im[y:y+h,x:x+w],(1400,1400),interpolation=cv2.INTER_CUBIC)
        q=np.hypot(*(np.mgrid[:1400,:1400]-699.5));a=np.clip((690-q)/3,0,1)*255;k=np.dstack([k,a]).astype(np.uint8)
    else:
        g=cv2.GaussianBlur(im,(0,0),4).astype(int);t=np.abs(g-g[4,4]).max(2)>28
        c=max(cv2.findContours(cv2.morphologyEx(t.astype(np.uint8),cv2.MORPH_OPEN,np.ones((31,31))),0,1)[0],key=cv2.contourArea)[:,0].astype(np.float32);S,D=c.sum(1),c[:,0]-c[:,1]
        q=np.array([c[S.argmin()],c[D.argmax()],c[S.argmax()],c[D.argmin()]],np.float32);m=q.mean(0);q=m+(q-m)*.975;print(n,im.shape,q.round().tolist());a,b=W[n];h=int(1800*b/a)
        k=cv2.warpPerspective(im,cv2.getPerspectiveTransform(q,np.array([[0,0],[1800,0],[1800,h],[0,h]],np.float32)),(1800,h),flags=cv2.INTER_CUBIC)
    cv2.imwrite(f'/tmp/bl/tex/n_{n}.png',k)
