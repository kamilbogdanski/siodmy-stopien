import numpy as np,cv2
from PIL import Image
R='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/'
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
a=np.asarray(Image.open(R+'Professions/Business_Female_03/Textures/f016_body_color.tga').convert('RGB').resize((2048,2048)),np.float32)/255; S=2048; k=S/700
g=a@np.array([.3,.59,.11],np.float32); sat=(a[...,0]-a[...,2])/np.maximum(a.max(2),.02)
Y,X=np.mgrid[:S,:S]/k; ell=lambda x,y,rx,ry:np.exp(-(((X-x)/rx)**2+((Y-y)/ry)**2)**2)
hand=(((X<235)|(X>480))&(Y<200))&(sat>.22)&(g>.3); hand=G(cv2.dilate(hand.astype(np.uint8),np.ones((9,9))).astype(np.float32),2)*((X<235)|(X>480))*(Y<205)
leg=(Y>500)&((X<212)|(X>488))&(sat>.2); leg=G(cv2.dilate(leg.astype(np.uint8),np.ones((7,7))).astype(np.float32),2)
bl=(X>292)&(X<408)&(Y>295)&(Y<462)&((sat>.3)|(g<.16))&(np.abs(X-350)<np.clip(60*(1-(Y-372)/92),0,60)); neck=(X>325)&(X<372)&(Y>300)&(Y<385)&(g>.45)
lum=(g/ max(np.median(g[(Y>380)&(Y<500)&(X>250)&(X<330)]),.01))[...,None]
o=np.clip(lum,0,2.2)**1.35*np.array([.040,.037,.046])            # czarna wełna
o=np.where((bl&~neck)[...,None],np.clip(g[...,None]*1.5+.05,0,1)*np.array([.62,.05,.07]),o)
o=np.where(neck[...,None],a*np.array([1.02,.95,.93]),o)
sh=(((X>125)&(X<220))|((X>480)&(X<580)))&(Y<150)&(sat<.2); o=np.where(sh[...,None],g[...,None]**1.1*.35*np.array([1,.96,1]),o)
gl=(g[...,None]**1.6*.16+.012)*np.array([1,.95,1.05]); o=o*(1-hand[...,None])+gl*hand[...,None]
st=a*np.array([.30,.24,.24])+.006; o=o*(1-leg[...,None])+st*leg[...,None]
Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save('rbt/f016_body_color.png')
h=np.asarray(Image.open(R+'Adults/Female_Adult_07/Textures/f007_head_color.tga').convert('RGB').resize((2048,2048)),np.float32)/255
g=h@np.array([.3,.59,.11],np.float32); X=X+0; ell=lambda x,y,rx,ry,p=2:np.exp(-(((X-x)/rx)**2+((Y-y)/ry)**2)**p)
face=ell(350,250,150,130,4)
sm=cv2.bilateralFilter(h,15,.09,14); q=h+(sm*.72+h*.28-h)*face[...,None]; gg=q@np.array([.3,.59,.11],np.float32)
hair=np.clip((.40-g)/.14,0,1)*(Y<330)*(1-ell(350,235,112,85,4)); hair=G(hair.astype(np.float32),1.5); hair=np.maximum(hair,((Y>430)&(X>330)).astype(np.float32)*(Y>540)*(X>330)*np.clip((.45-g)/.1,0,1))
q=q*(1-face[...,None]*.0); skin=np.clip((g-.3)/.1,0,1)*(1-hair); q=q*(1-skin[...,None])+(gg[...,None]*.24+q*.76)*np.array([1.03,1.0,.985])*skin[...,None]
q=q*(1-hair[...,None])+np.clip(g[...,None]*1.12,0,1)**1.12*np.array([1.18,.62,.42])*hair[...,None]
# usta: maska z odcienia różu wokół warg
rd=h[...,0]-h[...,1]; L=ell(350,287,36,17,3)*np.clip((rd-np.percentile(rd[(np.abs(X-350)<60)&(np.abs(Y-330)<10)],50)-.035)/.05,0,1); L=np.clip(G(L.astype(np.float32),2.2)*1.35,0,1)[...,None]
lp=np.clip(g[...,None]*1.25,0,1)**1.25*np.array([.92,.09,.12]); q=q*(1-L*.93)+lp*L*.93
for x,sx in((300,-1),(395,1)): # cień na powiekach, kreska, brew
    e=ell(x+sx*4,194,27,13)*.52; q*=1-e[...,None]*np.array([.62,.74,.70]); ln=np.exp(-((Y-(189-6*np.clip(1-((X-x)/21)**2,0,1)-np.clip((sx*(X-x)-14)/14,0,1)*5))/1.7)**2)*(np.abs(X-x-sx*4)<27); q*=1-G(ln.astype(np.float32),1.5)[...,None]*.88
    b=ell(x-sx*0+sx*3,176,30,7)*np.clip((.50-g)/.16,0,1); q*=1-b[...,None]*.55
    ck=ell(x+sx*30,250,30,18,1)*.16; q=q*(1-ck[...,None])+q*np.array([.98,.72,.70])*ck[...,None]
for x in(178,521): m=ell(x,269,6.2,6.2,4)[...,None]; q=q*(1-m)+np.clip(.62+.35*ell(x-1.5,267,3,3,1)[...,None],0,1)*np.array([.98,.95,.88])*m
Image.fromarray((np.clip(q,0,1)*255).astype(np.uint8)).save('rbt/f007_head_color.png')
im=Image.open(R+'Adults/Female_Adult_07/Textures/f007_opacity_color.tga').convert('RGBA'); c=np.asarray(im,np.float32)/255; print(im.size); g=c[...,:3]@np.array([.3,.59,.11],np.float32); c=c.copy(); c[...,:3]=np.clip(g[...,None]*1.12,0,1)**1.12*np.array([1.18,.62,.42]); Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save('rbt/f007_opacity_color.png')
a=Image.open('rbt/f016_body_color.png').resize((700,700)); b=Image.open('rbt/f007_head_color.png').resize((700,700)); W=Image.new('RGB',(1410,700)); W.paste(a,(0,0)); W.paste(b,(710,0)); W.save('ark.png')
# filc kapelusza
f=Image.open('rbt/felt_color.png').convert('L').convert('RGB'); x=np.asarray(f,np.float32)/255; x=x/x.mean()*.030; Image.fromarray((np.clip(x*np.array([1,.95,1.1]),0,1)*255).astype(np.uint8)).save('rbt/feltw_color.png'); Image.fromarray(np.full((64,64,3),(96,12,18),np.uint8)).save('rbt/bandw_color.png')
