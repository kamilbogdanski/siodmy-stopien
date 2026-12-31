# eksport postaci (atlas, cień kontaktowy w wierzchołkach, szkielet) i nagranych ruchów do gry
from cast2 import *
import json,cv2
from PIL import Image
KEEP=lambda b:not any(q in b for q in('Eye','Jaw','Lip','Tongue','Mouth','Massetter','Masseter','Caninus','Corner','Cheek','brow','Nose'))
def quat(q): return [q.x,q.y,q.z,q.w]
if sys.argv[1]=='anim':
    bpy.ops.wm.read_factory_settings(use_empty=True); O={}
    SP=dict(m=dict(idle=('m_idle_neutral_01',0,350,5),walk=('m_walk_fast_01',0,999,2),talk=('m_gestic_talk_neutral_01',532,1067,5),push=('m_try_door_outwards',93,94,1),torch=('m_cell_phone_textmessage',689,690,1),phone=('m_cell_phone_talk_01',637,638,1)),f=dict(idle=('f_idle_neutral_01',0,465,5),walk=('f_walk_fast_01',0,999,2),talk=('f_gestic_talk_neutral_01',0,409,5),sit=('f_sit_chair_idle_neutral_01',0,400,5)))
    B=None
    for g,L in SP.items():
        O[g]={}
        for k,(n,a,b,st) in L.items():
            R=clip(n,1); fr=list(range(a,min(b,len(R)-1)+(k in('walk',)),st)); B=B or [x for x in R[0] if x[:5]=='Bip01' and KEEP(x)]
            if k=='walk': N=len(R)-1; m=N//2; fr=[i*N/m for i in range(m)]; fr=[int(round(x)) for x in fr]; dur=N/30; stride=math.hypot(*(np.array(R[-1]['_p'])-R[0]['_p'])[:2]); 
            else: dur=max(1,len(fr))*st/30; stride=0
            q=np.array([[quat(R[i][x]) for x in B] for i in fr]); p=np.array([R[i]['_p'] for i in fr]); p0=np.array(R[0]['_p'])
            for i in range(1,len(q)): s=np.sign((q[i]*q[i-1]).sum(-1,keepdims=True)); q[i]*=np.where(s==0,1,s)
            if k=='walk': u=np.array(fr)/N; d=np.array(R[-1]['_p'])-R[0]['_p']; p[:,:2]-=p0[:2]+u[:,None]*d[:2]
            else: p[:,:2]-=p0[:2]
            O[g][k]=dict(n=len(fr),d=round(dur,3),s=round(stride,3),q=np.round(q*32767).astype('<i2').tobytes().hex(),p=[[round(float(c),4) for c in r] for r in p]); print(g,k,len(fr),round(dur,2),round(stride,2),flush=True)
    json.dump(dict(bones=B,clips=O),open('/tmp/mh/rooms/anim.json','w')); sys.exit()
n=sys.argv[1]; bpy.ops.wm.read_factory_settings(use_empty=True); s=cast(n); AN=json.load(open('/tmp/mh/rooms/anim.json')); B=AN['bones']; sex='f' if n in('nadia','lena','wera') else 'm'
# scal kości twarzy z głową
W=np.zeros((len(s.V),len(B)))
for j,b in enumerate(s.B):
    k=b
    while k not in B: k=s.B[s.par[s.B.index(k)]]
    W[:,B.index(k)]+=s.W[:,j]
rest=[s.rest[s.B.index(b)] for b in B]; par=[]
for b in B: i=s.par[s.B.index(b)]; par.append(-1 if i<0 else B.index(s.B[i]))
def frame(c,i=0):
    C=AN['clips'][sex][c]; q=np.frombuffer(bytes.fromhex(C['q']),'<i2').reshape(C['n'],len(B),4)[i]/32767; G=[]
    for j,b in enumerate(B):
        L=(rest[j] if par[j]<0 else rest[par[j]].inverted()@rest[j]).copy(); Q=Quaternion((q[j][3],*q[j][:3])); L=Matrix.Translation(L.translation)@Q.to_matrix().to_4x4()
        if par[j]<0: L.translation=Vector(C['p'][i])
        G.append(L if par[j]<0 else G[par[j]]@L)
    D=np.array([np.array(G[j]@rest[j].inverted()) for j in range(len(B))]); return np.einsum('vb,bij,vj->vi',W,D,np.c_[s.V,np.ones(len(s.V))])[:,:3],G
# wysokość bioder tak, by stopy stały na ziemi
dz={c:round(-float(np.percentile(np.concatenate([frame(c,i)[0][:,2] for i in range(0,AN['clips'][sex][c]['n'],max(1,AN['clips'][sex][c]['n']//8))]),.05 if c!='sit' else .05)),4) for c in AN['clips'][sex]}
V,_=frame('idle'); T=BVHTree.FromPolygons(V.tolist(),[f for f,m in zip(s.F,s.M) if 'opacity' not in m and 'glasses' not in m]); vn=np.zeros_like(V)
for f in s.F:
    a,b,c=V[f[0]],V[f[1]],V[f[2]]; k=np.cross(b-a,c-a)
    for i in f: vn[i]+=k
# wspólne normalne na szwach
key={}; idx=np.array([key.setdefault(tuple(np.round(v,4)),i) for i,v in enumerate(s.V)]); acc=np.zeros_like(vn); np.add.at(acc,idx,vn); sm=acc[idx]; vn=np.where((sm*vn).sum(1,keepdims=True)>0,sm,vn); vn/=np.maximum(np.linalg.norm(vn,axis=1,keepdims=True),1e-9)
rg=np.random.default_rng(2); RD=rg.normal(size=(40,3)); RD/=np.linalg.norm(RD,axis=1)[:,None]; ao=np.ones(len(V))
for i in range(len(V)):
    h=0
    for d in RD:
        d=d+vn[i]*1.02; d=d/np.linalg.norm(d); r=T.ray_cast(Vector(V[i]+vn[i]*.004),Vector(d),.38)
        if r[0] is not None: h+=1-r[3]/.38
        elif d[2]<0 and V[i,2]/-d[2]<.38: h+=1-(V[i,2]/-d[2])/.38
    ao[i]=1-h/len(RD)
ao=np.clip(np.nan_to_num(ao),0,1)**1.25
for f,m in zip(s.F,s.M):
    if 'opacity' in m: ao[f]=np.maximum(ao[f],.55)
ao=np.maximum(ao,.10)
# atlas 1536x1024: ciało po lewej, głowa u góry, reszta niżej
AW,AH=1536,1024; ms=sorted(set(s.M)); slot={}; ex=[(1024,512),(1280,512),(1024,768),(1280,768)]
for m in ms: slot[m]=(0,0,1024) if 'body' in m else (1024,0,512) if 'head' in m else (*ex.pop(0),256)
C=np.zeros((AH,AW,4),np.uint8); C[...,3]=255; N=np.zeros((AH,AW,3),np.uint8); N[...]=(128,128,90)
def im(m,k):
    for f in(f'/tmp/mh/rbt/{m}_{k}.png',getattr(s,'tx',{}).get(m,s.t)+f'{m}_{k}.tga'):
        if os.path.exists(f): return Image.open(f)
for m,(x,y,z) in slot.items():
    c=im(m,'color'); al=c.mode=='RGBA' and ('opacity' in m or 'glasses' in m); print(m,c.mode,c.size,'alfa' if al else ''); c=np.asarray(c.convert('RGBA').resize((z,z),Image.LANCZOS)).copy(); c[...,3]=c[...,3] if al else 255
    if al: # kolor włosów rozlany pod przezroczystość, żeby krawędzie nie czerniały
        f=c[...,:3].astype(np.float32); A=(c[...,3:]/255.)**3; o_=f*A; w_=A.copy()
        for g_ in(2,5,12,30,80): b_=cv2.GaussianBlur(f*A,(0,0),g_); k_=cv2.GaussianBlur(A,(0,0),g_)[...,None]; q_=np.clip(1-w_,0,1)*np.clip(k_*6,0,1); o_=o_+b_/np.maximum(k_,1e-4)*q_; w_=w_+q_
        c[...,:3]=np.clip(o_/np.maximum(w_,1e-3),0,255)
    C[y:y+z,x:x+z]=c
    q=im(m,'normal'); r=im(m,'specular')
    if q: N[y:y+z,x:x+z,:2]=np.asarray(q.convert('RGB').resize((z,z),Image.LANCZOS))[...,:2]
    N[y:y+z,x:x+z,2]=np.asarray(r.convert('L').resize((z,z),Image.LANCZOS)) if r else 8
vm={}; O=[]; IX=[]
for f,u,m in zip(s.F,s.U,s.M):
    x,y,z=slot[m]; u=np.array(u,float); 
    if m in('felt','belt','band','feltw','bandw'): u=u*.24+.02
    u=np.clip(u-np.floor(u.min(0)+1e-6),0,1); t=[]
    for i,(a,b) in zip(f,u):
        a=(x+1+a*(z-2))/AW; b=1-(y+1+(1-b)*(z-2))/AH; k=(i,round(a,5),round(b,5)); 
        if k not in vm: vm[k]=len(O); O.append((i,a,b))
        t.append(vm[k])
    for j in range(1,len(t)-1): IX+=[t[0],t[j],t[j+1]]
I=np.array([o[0] for o in O]); UV=np.array([o[1:] for o in O]); P=s.V[I]*10; lo,hi=P.min(0),P.max(0)
# normalne w pozie spoczynkowej
vr=np.zeros_like(s.V)
for f in s.F:
    a,b,c=s.V[f[0]],s.V[f[1]],s.V[f[2]]; k=np.cross(b-a,c-a)
    for i in f: vr[i]+=k
acc=np.zeros_like(vr); np.add.at(acc,idx,vr); sm=acc[idx]; vr=np.where((sm*vr).sum(1,keepdims=True)>0,sm,vr); vr/=np.maximum(np.linalg.norm(vr,axis=1,keepdims=True),1e-9)
z0=np.linalg.norm(vr,axis=1)<.5; hc=np.array(rest[B.index('Bip01 Head')].translation)+[0,0,.06]; c0=np.where((s.V[:,2]>hc[2]-.2)[:,None],hc,np.c_[np.zeros((len(s.V),2)),s.V[:,2]]); q0=s.V-c0; vr[z0]=(q0/np.maximum(np.linalg.norm(q0,axis=1,keepdims=True),1e-6))[z0]; print('naprawione normalne',z0.sum())
o4=np.argsort(-W[I],1)[:,:4]; w4=np.take_along_axis(W[I],o4,1); w4/=w4.sum(1,keepdims=True); wq=np.round(w4*255).astype(int); wq[:,0]+=255-wq.sum(1)
b=np.round((P-lo)/(hi-lo)*65535).astype('<u2').tobytes()+np.round(UV*65535).astype('<u2').tobytes()+np.array(IX,'<u2').tobytes()+o4.astype('u1').tobytes()+wq.astype('u1').tobytes()+np.round(vr[I]*127).astype('i1').tobytes()+np.round(ao[I]*255).astype('u1').tobytes()
open(f'/tmp/mh/rooms/rx_{n}.bin','wb').write(b); Image.fromarray(C).save(f'/tmp/mh/rooms/rx_{n}_c.png'); Image.fromarray(N).save(f'/tmp/mh/rooms/rx_{n}_n.png')
loc=[]
for j in range(len(B)): L=rest[j] if par[j]<0 else rest[par[j]].inverted()@rest[j]; loc.append([round(float(c)*10,4) for c in L.translation]+[round(c,5) for c in quat(L.to_quaternion())])
lamp=None
if n=='tomasz':
    _,G=frame('torch'); H=G[B.index('Bip01 R Hand')]; F=G[B.index('Bip01 R Finger2')]; p=(H.translation+F.translation)/2+Vector((0,-.0,-.03)); L=H.inverted()@Matrix.Translation(p); lamp=[round(c*10,3) for c in L.translation]+[round(c,4) for c in quat(L.to_quaternion())]; print('ręka z latarką',[round(c,2) for c in H.translation])
json.dump(dict(nv=len(O),nf=len(IX),lo=lo.round(4).tolist(),hi=hi.round(4).tolist(),par=par,loc=loc,dz=dz,g=sex,lamp=lamp),open(f'/tmp/mh/rooms/rx_{n}.json','w')); print('OK',n,len(O),len(IX)//3,dz,'cień',ao.mean().round(2),flush=True)
