# obrys kredą bez rysów twarzy i kresek w środku: z kadru zostaje tylko zewnętrzna linia
import cv2,numpy as np
im=cv2.imread('/tmp/zi/wy/k_kreda_0.6_1.png');g=im.max(2).astype(np.float32);d=g-cv2.medianBlur(im.max(2),31).astype(np.float32)
m=((d>13)).astype(np.uint8);roi=np.zeros_like(m);cv2.fillPoly(roi,[np.int32([[400,185],[440,150],[500,155],[640,160],[680,175],[670,200],[560,205],[700,275],[800,310],[860,395],[940,400],[940,440],[870,455],[860,500],[825,525],[780,500],[700,420],[590,345],[590,400],[560,412],[500,320],[430,315],[420,270],[445,230],[400,215]])],1);roi=cv2.dilate(roi,np.ones((9,9)));m*=roi
k,l,st,_=cv2.connectedComponentsWithStats(m,8);m=np.isin(l,[i for i in range(1,k) if st[i,4]>12]).astype(np.uint8)
cz=cv2.inpaint(im,cv2.dilate(m,np.ones((7,7))),5,cv2.INPAINT_TELEA).astype(np.float32)
P=np.float32([(505,204),(560,190),(628,173),(655,168),(669,179),(655,191),(615,197),(568,214),(566,231),(620,247),(665,268),(725,290),(795,318),(830,360),(853,401),(900,403),(931,420),(921,442),(880,446),(846,440),(812,404),(765,368),(748,372),(790,430),(825,468),(850,485),(846,508),(821,518),(800,500),(768,460),(715,425),(688,390),(612,347),(575,326),(548,304),(541,316),(560,358),(580,378),(574,402),(553,396),(520,347),(495,297),(482,258),(486,234),(474,222),(448,222),(424,206),(415,187),(430,170),(460,164),(488,176)])
n_=len(P);U=np.linspace(0,n_,900,endpoint=False);K=U.astype(int);u=(U-K)[:,None];p0,p1,p2,p3=[P[(K+q)%n_] for q in(-1,0,1,2)];c=.5*(2*p1+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u**2+(3*p1-p0-3*p2+p3)*u**3)
w=np.random.default_rng(5).normal(0,1,(900,2));w=np.stack([cv2.GaussianBlur(w[:,i:i+1],(1,31),9)[:,0] for i in(0,1)],1)*4;c=np.int32((c+w).round())[:,None]
L=np.zeros(m.shape,np.float32);cv2.polylines(L,[c],True,1.,4,cv2.LINE_AA);r=np.random.default_rng(3);n=cv2.GaussianBlur(r.random(m.shape).astype(np.float32),(0,0),.8);n=(n-n.min())/(n.max()-n.min());gr=cv2.GaussianBlur(r.random(m.shape).astype(np.float32),(0,0),9);gr=(gr-gr.min())/(gr.max()-gr.min())
a=cv2.GaussianBlur(L,(0,0),.7)*np.clip(n*2.2-.35,0,1)*(.55+.6*gr)+cv2.GaussianBlur(L,(0,0),3)*.16;a=np.clip(a,0,.95)[...,None]
o=cz*(1-a)+np.float32([228,226,205])*a;o+=r.normal(0,1.5,o.shape[:2])[...,None]*cv2.dilate(m,np.ones((7,7)))[...,None]
cv2.imwrite('/tmp/wan/we/kreda.png',o.clip(0,255).astype(np.uint8))
