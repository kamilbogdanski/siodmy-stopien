# zdejmuje zabłąkane włosy i kreski z czoła: mediana w zaznaczonym prostokącie z miękkim brzegiem
import cv2,numpy as np
for n,(x0,y0,x1,y1) in dict(bruno=(385,185,478,250),halski=(345,165,500,268)).items():
    f=f'/tmp/zi/wy/p_{n}_0.66_1.png';im=cv2.imread(f).astype(np.float32);m=np.zeros(im.shape[:2],np.float32);m[y0:y1,x0:x1]=1;m=cv2.GaussianBlur(m,(0,0),7)[...,None]
    g=cv2.medianBlur(im.astype(np.uint8),15).astype(np.float32);g=cv2.GaussianBlur(g,(0,0),1.5);d=np.abs(im-g).max(2);w=np.clip((d-5)/5,0,1);w=cv2.dilate(w,np.ones((3,3)));w=cv2.GaussianBlur(w,(0,0),1)[...,None]
    g+=np.random.default_rng(1).normal(0,1.6,im.shape[:2])[...,None];cv2.imwrite(f'/tmp/zi/wy/p_{n}_0.66_1.png',(im*(1-m*w)+g*m*w).clip(0,255).astype(np.uint8))
a=[cv2.imread(f'/tmp/zi/wy/p_{n}_0.66_1.png')[100:600,200:620] for n in('bruno','halski')];cv2.imwrite('/tmp/b.png',np.hstack(a))
