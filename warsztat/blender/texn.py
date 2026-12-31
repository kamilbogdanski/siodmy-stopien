from hum import *
import cv2
T=A+'textures/'; np.random.seed(7); S=2048
rd=lambda f:cv2.resize(cv2.imread(T+f),(S,S),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
v=body('male',age=.8,muscle=.55,weight=.5,height=.5); v[:,1]-=v[:NB,1].min(); e=v[J['eye.L____head']].mean(0); off=np.array([0,e[1]-16.88,e[2]-1.29]); vv=v[:NB]-off
pos=np.full((S,S,3),-99.,np.float32); q=np.stack([UV[:,0]*S,(1-UV[:,1])*S],1)
for f,u in zip(FV,FU):
    if max(f)>=NB or vv[f][:,1].min()<15 or np.abs(vv[f][:,0]).max()>1.2: continue
    for t in((0,1,2),(0,2,3)):
        a,b,c=q[u[list(t)]]; P=vv[f[list(t)]]; x0,y0=np.floor(np.minimum(np.minimum(a,b),c)).astype(int)-1; x1,y1=np.ceil(np.maximum(np.maximum(a,b),c)).astype(int)+2; d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(d)<1e-6 or x1-x0>300: continue
        Y,X=np.mgrid[max(y0,0):min(y1,S),max(x0,0):min(x1,S)]; X=X+.5;Y=Y+.5; w1=((X-a[0])*(c[1]-a[1])-(c[0]-a[0])*(Y-a[1]))/d; w2=((b[0]-a[0])*(Y-a[1])-(X-a[0])*(b[1]-a[1]))/d; m=(w1>-.06)&(w2>-.06)&(w1+w2<1.06); pos[Y[m].astype(int),X[m].astype(int)]=(P[0]+w1[m][:,None]*(P[1]-P[0])+w2[m][:,None]*(P[2]-P[0]))
ok=pos[...,0]>-50; X,Y,Z=[pos[...,k] for k in range(3)]; ax=np.abs(X); ss=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
line=16.40+.62*np.clip(ax-.34,0,1)**1.25; b=(1-ss(line-.20,line+.09,Y))*ss(15.35,15.75,Y)*ss(.35,.7,Z); lips=np.exp(-((X/.30)**2+((Y-16.22)/.085)**2)**2)*(Z>1.2); b=b*(1-lips); b=G(np.where(ok,b,0).astype(np.float32),2)
mid=rd('skin_middleage_caucasian_male.jpg'); old=rd('skin_old_caucasian_male.jpg'); old=old*(mid[ok].mean(0)/old[ok].mean(0)); hp=old-G(old,14); sk=mid*.62+(old)*.38+hp*.55
g=sk.mean(2,keepdims=True); sk=(g+(sk-g)*.82)*np.array([.90,.90,.93])
ue=np.exp(-(((ax-.31)/.24)**2+((Y-16.72)/.075)**2))*(Z>.9)*ok; sk*=1-ue[...,None]*np.array([.16,.22,.17]); red=(np.exp(-((X/.22)**2+((Y-16.62)/.16)**2))*.6+np.exp(-(((ax-.5)/.25)**2+((Y-16.6)/.2)**2))*.4)*ok; sk*=1-red[...,None]*np.array([.12,.12,0])
n=np.random.rand(S,S).astype(np.float32); d=np.zeros((S,S),np.float32)
for ang in(20,75,130): k=cv2.warpAffine(np.eye(5,dtype=np.float32)*0+np.array([[0]*5,[0]*5,[0,1,1,1,0],[0]*5,[0]*5],np.float32),cv2.getRotationMatrix2D((2,2),ang,1),(5,5)); d=np.maximum(d,cv2.filter2D((np.random.rand(S,S)>.982).astype(np.float32),-1,k))
d=np.clip(d,0,1); pat=.75+.5*G(np.random.rand(S,S).astype(np.float32),18)-.25; bm=(b*pat); sk*=1-(bm*(.17+.62*G(d,.55)))[...,None]*np.array([.85,.95,1.])
cv2.imwrite(T+'tom_skin.png',np.clip(sk*255,0,255).astype(np.uint8))
gr=sk.mean(2); ht=np.clip(.5+(gr-G(gr,10))*3.2-G(d,.6)*b*.0+(G(np.random.rand(S,S).astype(np.float32),1.1)-.5)*.35,0,1); cv2.imwrite(T+'tom_skin_h.png',(ht*255).astype(np.uint8))
# trencz
hexc=lambda h:np.array([int(h[i:i+2],16) for i in(5,3,1)],np.float32)/255
im=np.zeros((S,S,3),np.float32); im[:]=hexc('#74695a'); k=S/500; box=lambda x0,x1,y0,y1:(slice(int(y0*k),int(y1*k)),slice(int(x0*k),int(x1*k)))
im[box(276,500,150,300)]=hexc('#2b2a2d'); im[box(313,500,295,500)]=hexc('#2b2a2d'); im[box(214,390,28,100)]=hexc('#cfc8b8'); im[box(240,279,92,151)]=hexc('#2a1c20'); im[box(403,482,20,99)]=hexc('#3a2c20')
yy,xx=np.mgrid[:S,:S]; tw=((xx+yy)%6<3)*.06-.03; big=G(np.random.rand(S,S).astype(np.float32),40); big=(big-big.mean())/big.std()*.022; sm=(G(np.random.rand(S,S).astype(np.float32),1)-.5)*.3; im*=(1+tw+big+sm)[...,None]
o=rd('outfit_toigo_male_double-breasted_suit.jpg'); r=box(403,482,20,99); im[r]*=(o[r].mean(2)/o[r].mean()*1.0)[...,None]
s=np.zeros((S,S),bool); r=box(240,279,92,151); s[r]=(((xx+yy)%74)<9)[r]; im[s]=hexc('#8f8168')
cv2.imwrite(T+'tom_coat.png',np.clip(im*255,0,255).astype(np.uint8)); cv2.imwrite('/tmp/mh/g.png',np.hstack([(np.clip(sk,0,1)*255).astype(np.uint8)[200:1900,1250:2048],np.dstack([b*255]*3).astype(np.uint8)[200:1900,1250:2048],(np.clip(im,0,1)*255).astype(np.uint8)[:1700:2,::2]*1]) if 0 else np.hstack([(np.clip(sk,0,1)*255).astype(np.uint8)[600:1400,1500:2048],np.dstack([b*255]*3).astype(np.uint8)[600:1400,1500:2048],cv2.resize((np.clip(im,0,1)*255).astype(np.uint8),(800,800))]))
