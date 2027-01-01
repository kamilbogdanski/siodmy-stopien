"""Podmienia same obrazy wnętrza po nowym renderze; bryła, siatka i światła zostają. python3 obrazy_wstaw.py bar"""
import json,re,sys,numpy as np
from PIL import Image
n=sys.argv[1];R='/tmp/mh/rooms/';K=__file__.rsplit('/warsztat/',1)[0]+'/';G=K+f'scenografia/{n}/';W=K+f'przegladarka/scenografia/{n}/'
roz=lambda p:Image.open(p).size
def zapis(im,p,q,f=3): im.resize(roz(p),f).save(p,quality=q,method=6)   # zawsze w rozmiarze pliku, który podmieniamy
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
im=Image.open(R+n+'.png').convert('RGB');w,h=im.size;assert (w,h)==roz(G+'tlo.webp'),(w,h)
al=Image.open(R+n+'_alb.png').convert('RGB')
I=np.load(R+n+'_hdr.npz')['i'].astype(np.float32).max(2);s=lin(np.asarray(im,np.float32)/255).max(2);r=I/np.maximum(s,.05);med=np.median(r[(s>.1)&(s<.4)])
e=np.clip(np.log2(np.maximum(r/med,1e-3)),0,4)/4*np.clip((I/med-.55)/.6,0,1)
nn=np.load(R+n+'_norm.npz')['n'].astype(np.float32);nn=np.stack([nn[...,0],nn[...,2],-nn[...,1]],-1)
zapis(im,G+'tlo.webp',95);zapis(al,G+'kolor.webp',88);zapis(Image.fromarray((e*255).astype(np.uint8)),G+'energia.webp',90,4)
zapis(Image.fromarray(((np.clip(nn,-1,1)*.5+.5)*255).astype(np.uint8)),G+'normalne.webp',88,4)
zapis(im,W+'tlo.webp',86,1);zapis(al,W+'albedo.webp',80,1)
