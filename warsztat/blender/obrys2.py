# obrys kredą z sylwetki prawdziwego modelu człowieka leżącego twarzą w dół
from h2 import *
import cv2
bpy.ops.wm.read_factory_settings(use_empty=True)
def poza(a,P):
    B='Bip01 '
    for q in(('R UpperArm','R Forearm',(-.93,0,.36)),('R Forearm','R Hand',(.30,0,.95)),('R Hand','R Finger2',(.50,0,.86)),
             ('L UpperArm','L Forearm',(.62,0,-.78)),('L Forearm','L Hand',(.80,0,-.60)),('L Hand','L Finger2',(.93,0,-.36)),
             ('R Thigh','R Calf',(-.34,0,-.94)),('R Calf','R Foot',(.16,0,-.98)),('L Thigh','L Calf',(.86,0,-.50)),('L Calf','L Foot',(-.30,0,-.95)),
             ('R Foot','R Toe0',(-.66,0,-.75)),('L Foot','L Toe0',(.75,0,-.66)),('Neck','Head',(-.20,0,.98))):
        try: aim(a,P,B+q[0],B+q[1],q[2])
        except Exception as e: print('pomijam',q[0],e)
h=human2('marek','m_idle_neutral_01',0,(0,0,0),0,poza,1,10)
me=h.o.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3)[:,[0,2]]*float(h.o.scale[0]); me.calc_loop_triangles(); T=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',T); T=T.reshape(-1,3)
print('rozmiar',V.min(0),V.max(0)); K=110; c=(V.min(0)+V.max(0))/2; n=2400; X=((V-c)*[K,-K]+n/2).astype(np.int32); M=np.zeros((n,n),np.uint8)
for t in T: cv2.fillConvexPoly(M,X[t],255)
M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((25,25))); M=cv2.dilate(M,cv2.getStructuringElement(2,(43,43))); M=cv2.GaussianBlur(M,(0,0),11); M=((M>110)*255).astype(np.uint8)
C=max(cv2.findContours(M,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0].astype(float); R_=np.random.default_rng(5); L=np.zeros((n,n),np.float32)
C=C[::14]; m=len(C); dr=lambda s: np.interp(np.arange(m),np.linspace(0,m,m//s),R_.normal(0,1,m//s))
# dwa pociągnięcia kredą, ręka trochę ucieka, linia miejscami słabsza
for k in range(2):
    D=C+np.stack([dr(9),dr(9)],1)*(3+k*6); P=dr(5)
    for i in range(m):
        if (i+k*40)%97 in(0,1): continue
        a,b=D[i],D[(i+1)%m]; q=np.zeros_like(L[:1,:1]); v=float(np.clip(.82-.3*k+.2*P[i],.25,1)); cv2.line(L,tuple(int(z) for z in a),tuple(int(z) for z in b),v,int(17+4*np.clip(P[i],-1,1)-k*7),cv2.LINE_AA)
z=R_.random((n,n)).astype(np.float32); z=cv2.GaussianBlur(z,(0,0),2.2); z=(z-z.mean())/z.std(); z2=cv2.GaussianBlur(R_.random((n,n)).astype(np.float32),(0,0),9); z2=(z2-z2.mean())/z2.std()
A=np.clip(cv2.GaussianBlur(L,(0,0),2.4)*1.15*np.clip(.72+.42*z+.2*z2,0,1.1),0,1)+cv2.GaussianBlur(L,(0,0),22)*.10
o=np.full((n,n,4),255,np.uint8); o[...,:3]=(226,232,230); o[...,3]=(np.clip(A,0,1)*255).astype(np.uint8); cv2.imwrite('/tmp/bl/tex/n_obrys2.png',o) if os.path.isdir('/tmp/bl/tex') else None; cv2.imwrite('/tmp/mh/obrys2.png',o); g=np.full((n,n,3),60,np.uint8); a=o[...,3:]/255.; cv2.imwrite('/tmp/mh/ark.png',cv2.resize((g*(1-a)+o[...,:3]*a).astype(np.uint8),(800,800),interpolation=3)); print('bok w jednostkach',n/K)
