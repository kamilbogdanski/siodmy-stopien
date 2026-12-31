import cv2,numpy as np
# rozjaśnienie głębokich cieni na twarzy detektywa (oczy pod rondem); wynik z R_, więc można powtarzać
P='/tmp/mh/out/P_tomasz.png'; B='/tmp/mh/out/P0_tomasz.png'
import os,shutil
if not os.path.exists(B): shutil.copy(P,B)
im=cv2.imread(B,-1); m=im[...,:3].astype(np.float32)/255; h,w=m.shape[:2]; y,x=np.mgrid[:h,:w]; k=np.exp(-(((x-285)/115)**2+((y-345)/62)**2)**2)[...,None]
im[...,:3]=np.clip((m*(1-k)+k*np.maximum(m,0)**.62*.92)*255,0,255); cv2.imwrite(P,im)
