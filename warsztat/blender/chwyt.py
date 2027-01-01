# chwyt latarki: układa prawą dłoń detektywa na trzonku. python chwyt.py [zapis] -> podgląd /tmp/rk/*.png; z "zapis" zmienia ruch.json i model.json (przeglądarka) oraz /tmp/rk/chwyt.json (dla Godota)
import json,base64,sys,os,math,numpy as np
R=os.path.abspath(__file__).rsplit('/warsztat/',1)[0]+'/przegladarka/postacie/'
A=json.load(open(R+'ruch.json')); M=json.load(open(R+'tomasz/model.json')); B=[b[6:] for b in A['bones']]; I=B.index; par=M['par']; T=A['clips']['m']['torch']
# kwaterniony x,y,z,w
def qm(a,b): x,y,z,w=a; X,Y,Z,W=b; return np.array([w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W,w*W-x*X-y*Y-z*Z])
inv=lambda q:np.array([-q[0],-q[1],-q[2],q[3]])
def rot(q,v): u=np.array(q[:3]); v=np.array(v,float); t=2*np.cross(u,v); return v+q[3]*t+np.cross(u,t)
def ax(a,k): a=np.array(a)/np.linalg.norm(a); return np.array([*(a*math.sin(k/2)),math.cos(k/2)])
n=lambda v:np.array(v)/np.linalg.norm(v)
def zm(m):  # macierz (kolumny) -> kwaternion
    t=np.trace(m); w=math.sqrt(max(1e-9,1+t))/2; return n([ (m[2,1]-m[1,2])/(4*w),(m[0,2]-m[2,0])/(4*w),(m[1,0]-m[0,1])/(4*w),w]) if w>.05 else _zm(m)
def _zm(m):
    i=int(np.argmax(np.diag(m))); j,k=(i+1)%3,(i+2)%3; s=math.sqrt(1+m[i,i]-m[j,j]-m[k,k])*2; q=np.zeros(4); q[i]=s/4; q[3]=(m[k,j]-m[j,k])/s; q[j]=(m[j,i]+m[i,j])/s; q[k]=(m[k,i]+m[i,k])/s; return q
Q=np.frombuffer(base64.b64decode(T['q0'] if 'q0' in T else T['q']),'<i2').reshape(-1,4).astype(float).copy(); Q/=np.linalg.norm(Q,axis=1)[:,None]
def fk(Q):
    P,G=[None]*len(B),[None]*len(B)
    for i in range(len(B)):
        l=np.array(M['loc'][i][:3]) if i else np.array([0,0,8.955]); p=par[i]
        if p<0: P[i],G[i]=l,Q[i]
        else: P[i],G[i]=P[p]+rot(G[p],l),qm(G[p],Q[i])
    return P,G
def ustaw(Q,i,g,G): Q[i]=qm(inv(G[par[i]]),g)   # obrót i-tej kości w świecie
P,G=fk(Q); W=P[I('R Hand')]; K=[P[I(f'R Finger{k}')] for k in(1,2,3,4)]; f=n(sum(K)/4-W); l=n(K[0]-K[3]); l=n(l-f*l@f)
nn=np.cross(f,l); tip=P[I('R Finger22')]; nn*=np.sign((tip-K[1])@nn) or 1   # w stronę wnętrza dłoni
print('przedramię',n(W-P[I('R Forearm')]).round(2),'palce',f.round(2),'kciuk w',l.round(2),'wnętrze',nn.round(2),'dłoń',W.round(2))
TH=math.radians(float(os.environ.get('KAT','38'))); cel=n([.0,-1,-.16])   # przód postaci to -Y
# 1. obrót dłoni: trzonek do przodu, wnętrze dłoni do ciała (prawa ręka jest po stronie W[0])
a0=f*math.cos(TH)+l*math.sin(TH); s=-np.sign(W[0]); n1=n(np.array([s,0,0])+np.array([0,0,float(os.environ.get('SKOS','-.25'))])); n1=n(n1-cel*(n1@cel))
F0=np.stack([a0,nn,np.cross(a0,nn)],1); F1=np.stack([cel,n1,np.cross(cel,n1)],1); D=zm(F1@F0.T)
# skręt wokół przedramienia idzie na przedramię, reszta na nadgarstek
fa=n(W-P[I('R Forearm')]); tw=n([*(fa*(np.array(D[:3])@fa)),D[3]]); ustaw(Q,I('R Forearm'),qm(ax(fa,0) if 0 else tw,G[I('R Forearm')]),G); H=qm(D,G[I('R Hand')]); P,G=fk(Q); ustaw(Q,I('R Hand'),H,G); P,G=fk(Q)
W=P[I('R Hand')]; K=[P[I(f'R Finger{k}')] for k in(1,2,3,4)]; f=n(sum(K)/4-W); l=n(K[0]-K[3]); l=n(l-f*l@f); nn=rot(D,nn); a=cel
zg=math.degrees(math.acos(np.clip(n(W-P[I('R Forearm')])@f,-1,1))); print('zgięcie nadgarstka',round(zg))
r=.155; C=W+(sum(K)/4-W)*.78+nn*(r+.13)   # środek trzonka we wnętrzu dłoni
odl=lambda p:np.linalg.norm((p-C)-a*((p-C)@a))
# 2. palce: zgięcia dobrane tak, żeby leżały na trzonku
for k in(1,2,3,4):
    j=[I(f'R Finger{k}{e}') for e in('','1','2')]; h=n(np.cross(f,nn)); Qb=Q.copy(); naj=(1e9,)
    Pb,Gb=fk(Qb); pr=[Gb[x] for x in j]; d0=[n(Pb[j[1]]-Pb[j[0]]),n(Pb[j[2]]-Pb[j[1]])]; L=[np.linalg.norm(Pb[j[1]]-Pb[j[0]]),np.linalg.norm(Pb[j[2]]-Pb[j[1]])]; L.append(L[1]*.85)
    def kier(t): return n(f*math.cos(t)+nn*math.sin(t))
    for A1 in range(15,91,5):
        for A2 in range(25,106,5):
            for A3 in range(20,71,10):
                p=[Pb[j[0]]]; t=0
                for x,y in zip((A1,A2,A3),L): t+=math.radians(x); p.append(p[-1]+kier(t)*y)
                m=[(p[i]+p[i+1])/2 for i in range(3)]+[p[3]]; e=sum((odl(q)-(r+.085))**2 for q in m)+1e-6*(A1-60)**2+1e-6*(A2-70)**2
                if min(odl(q) for q in m)<r+.05: e+=.05
                if e<naj[0]: naj=(e,A1,A2,A3)
    print('palec',k,naj); t=0; kon=Pb[j[0]]
    for i,x in enumerate(naj[1:]):
        t+=math.radians(x); P,G=fk(Q); d=n(P[j[i+1]]-P[j[i]]) if i<2 else n(rot(G[j[2]],rot(inv(Gb[j[2]]),d0[1]))); v=kier(t); c=np.cross(d,v); k_=math.atan2(np.linalg.norm(c),d@v); ustaw(Q,j[i],qm(ax(c if np.linalg.norm(c)>1e-6 else h,k_),G[j[i]]),G)
# 3. kciuk leży na trzonku z drugiej strony i wskazuje do przodu
j=[I('R Finger0'),I('R Finger01'),I('R Finger02')]; P,G=fk(Q); gora=n(l-a*(l@a)); naj=None
P0=P[j[0]]; L=[np.linalg.norm(P[j[1]]-P0),np.linalg.norm(P[j[2]]-P[j[1]])]; cel1=C+gora*(r+.10)*.80+nn*(r+.10)*-.15+a*((P0-C)@a+L[0]*.9); 
v=[n(cel1-P0)]; p1=P0+v[0]*L[0]; cel2=C+gora*(r+.09)+nn*(r+.09)*.35+a*((p1-C)@a+L[1]); v.append(n(cel2-p1)); p2=p1+v[1]*L[1]; v.append(n(C+(gora*.9+nn*.55)*(r+.07)+a*((p2-C)@a+L[1])-p2))
for i in range(3):
    P,G=fk(Q); d=n(P[j[i+1]]-P[j[i]]) if i<2 else n(rot(G[j[2]],M['loc'][j[2]][:3])); c=np.cross(d,v[i]); ustaw(Q,j[i],qm(ax(c,math.atan2(np.linalg.norm(c),d@v[i])),G[j[i]]),G)
P,G=fk(Q)
# latarka: oś modelu to -Y w stronę światła
y=-a; x=n(np.cross(y,[0,0,1])); z=np.cross(x,y); hq=G[I('R Hand')]; gl=zm(np.stack([x,y,z],1)); srodek=C+a*(-.45+float(os.environ.get('WYS','.35'))); LP=rot(inv(hq),srodek-W); LQ=qm(inv(hq),gl); lamp=[*LP.round(4).tolist(),*LQ.round(5).tolist()]; print('lampa',lamp)
if 'zapis' in sys.argv:
    T.setdefault('q0',T['q']); q=np.round(Q*32767).astype('<i2'); T['q']=base64.b64encode(q.tobytes()).decode(); M['lamp']=lamp; json.dump(A,open(R+'ruch.json','w'),separators=(',',':')); json.dump(M,open(R+'tomasz/model.json','w'),separators=(',',':'))
    json.dump(dict(kosci={b:Q[i].tolist() for i,b in enumerate(B) if ' ' in b and b.startswith('R ') and any(s in b for s in('Clav','Upper','Fore','Hand','Finger'))},lampa=lamp),open('/tmp/rk/chwyt.json','w')); print('ZAPISANE')
# podgląd
import bpy
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); d=open(R+'tomasz/model.bin','rb').read(); N=M['nv']; o=0
V=np.frombuffer(d,'<u2',N*3).reshape(-1,3)/65535*(np.array(M['hi'])-M['lo'])+M['lo']; o+=N*6; UV=np.frombuffer(d,'<u2',N*2,o).reshape(-1,2)/65535; o+=N*4; ix=np.frombuffer(d,'<u2',M['nf'],o).reshape(-1,3); o+=M['nf']*2; si=np.frombuffer(d,'u1',N*4,o).reshape(-1,4); o+=N*4; sw=np.frombuffer(d,'u1',N*4,o).reshape(-1,4)/255.
Q0=np.array([M['loc'][i][3:] for i in range(len(B))]); PR,GR=[None]*len(B),[None]*len(B)
for i in range(len(B)):
    p=par[i]; L=np.array(M['loc'][i][:3]); PR[i],GR[i]=(L,Q0[i]) if p<0 else (PR[p]+rot(GR[p],L),qm(GR[p],Q0[i]))
def rotn(q,v): u=q[:3]; t=2*np.cross(u,v); return v+q[3]*t+np.cross(u,t)
S=np.zeros((N,3))
for i in range(len(B)):
    w=(sw*(si==i)).sum(1); k=w>0
    if k.any(): S[k]+=w[k,None]*(rotn(G[i],rotn(inv(GR[i]),V[k]-PR[i]))+P[i])
S/=sw.sum(1)[:,None]; me=bpy.data.meshes.new('m'); me.from_pydata(S.tolist(),[],ix.tolist()); uv=me.uv_layers.new(); uv.data.foreach_set('uv',UV[ix.ravel()].ravel().copy()); me.shade_smooth(); ob=bpy.data.objects.new('m',me); sc=bpy.context.scene; sc.collection.objects.link(ob)
mt=bpy.data.materials.new('k'); mt.use_nodes=True; t=mt.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(R+'tomasz/kolor.webp'); mt.node_tree.links.new(t.outputs[0],mt.node_tree.nodes['Principled BSDF'].inputs[0]); me.materials.append(mt)
for c,ra,h,yy in(((.03,.03,.04,1),r,1.7,-.45),((.06,.06,.07,1),.26,.42,-1.4),((1,.9,.6,1),.2,.05,-1.62)):
    bpy.ops.mesh.primitive_cylinder_add(radius=ra,depth=h,vertices=32); q=bpy.context.object; m=bpy.data.materials.new('c'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=c; q.data.materials.append(m); g=(x,y,z); q.matrix_world=[[g[0][k],-g[2][k],g[1][k],(srodek+y*yy)[k]] for k in range(3)]+[[0,0,0,1]]
    q.matrix_world=__import__('mathutils').Matrix([[g[0][k],-g[2][k],g[1][k],(srodek+y*yy)[k]] for k in range(3)]+[[0,0,0,1]])
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.6,.65,.7,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
su=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); su.data.energy=3; su.rotation_euler=(.6,.5,.3); sc.collection.objects.link(su); cd=bpy.data.cameras.new('c'); cd.type='ORTHO'; co=bpy.data.objects.new('c',cd); sc.collection.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.render.resolution_x=sc.render.resolution_y=420; sc.render.threads_mode='FIXED'; sc.render.threads=3; sgn=np.sign(W[0]); ce=C
for nm,v,ska in(('bok',(sgn*10,-1,2),3.4),('wew',(-sgn*6,-6,3),3.4),('gora',(sgn*2,-3,10),3.4),('przod',(sgn*4,-10,3),3.4),('postac',(sgn*7,-7,7),20)):
    cd.ortho_scale=ska; t=Vector(ce) if ska<9 else Vector((0,0,9)); co.location=t+Vector(v).normalized()*40; co.rotation_euler=(t-co.location).to_track_quat('-Z','Y').to_euler(); cd.clip_start=.1 if ska>9 else 40-2.2; sc.render.filepath=f'/tmp/rk/{nm}.png'; bpy.ops.render.render(write_still=True)
