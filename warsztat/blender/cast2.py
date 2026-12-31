from rb import *
import bmesh
from mathutils.bvhtree import BVHTree
gs=lambda x,c,w:math.exp(-((x-c)/w)**2)
def grid(P,nu,nv,ru=1,rv=1):
    F=[[j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i] for j in range(nv-1) for i in range(nu-1)]; U=[[(i%nu/(nu-1)*ru,i//nu/(nv-1)*rv) for i in f] for f in F]; return np.array(P,float),F,U
def one(s,n,b): W=np.zeros((n,len(s.B))); W[:,s.B.index(b)]=1; return W
def hat(s,k='head'):
    B=[s.B.index(b) for b in s.B if b=='Bip01 Head' or s.under(b,'Bip01 Head')]; hv=s.V[s.W[:,B].sum(1)>.6]; top=hv[:,2].max(); y0=(top-.088)*10; r=hv[np.abs(hv[:,2]*10-y0)<.12]*10; r=np.c_[r[:,0],r[:,2],-r[:,1]]
    c=np.array([(r[:,0].max()+r[:,0].min())/2,0,(r[:,2].max()+r[:,2].min())/2]); rx=(r[:,0].max()-r[:,0].min())/2+.05; rz=(r[:,2].max()-r[:,2].min())/2+.05; n=49; A=[-math.pi/2+2*math.pi*i/(n-1) for i in range(n)]
    def side(a,t):
        f=math.sin(a); H=.88+.12*f; p=sum(gs(a,math.pi/2+d,.40) for d in(-.80,.80))*t**1.3*.30; k=(1-.15*t-.07*t**5)*(1-p); return np.array([c[0]+rx*k*math.cos(a),y0+H*t,c[2]+rz*k*math.sin(a)-.04*t])
    Cr=[side(a,t) for t in np.linspace(0,1,9) for a in A]
    for q in(.94,.8,.6,.36,.12,.01):
        for a in A: e=side(a,1); m=np.array([c[0],0,c[2]-.04]); x=m[0]+(e[0]-m[0])*q; z=m[2]+(e[2]-m[2])*q; u=1-q; Cr.append([x,e[1]*q+(y0+.88)*(1-q)+.07*math.sin(min(1,u*3)*math.pi/2)-.36*gs(x-c[0],0,.30)*min(1,u*3.2)*(1-.25*(z-m[2])/rz),z])
    Bm=[]
    for j in range(9):
        t=j/8
        for a in A: f=max(0,math.sin(a)); b=max(0,-math.sin(a)); sd=abs(math.cos(a)); w=1+t*(.40+.10*f-.03*b); Bm.append([c[0]+rx*w*math.cos(a),y0+.03-.17*t**1.3*f*f+.16*t**2.2*sd**3+.20*t*t*b-.03*math.sin(t*math.pi),c[2]+rz*w*math.sin(a)])
    lo=[[x,y-.035,z] for x,y,z in Bm]
    bd=[]
    for t,o in((.0,1.02),(.01,1.06),(.245,1.05),(.255,1.01)):
        for a in A: p=side(a,t); p[0]=c[0]+(p[0]-c[0])*o; p[2]=c[2]+(p[2]-c[2])*o; bd.append(p)
    from mathutils import Euler
    R=np.array(Euler((math.radians(3),0,math.radians(-4)),'XYZ').to_matrix()); o=np.array([c[0],y0,c[2]])
    def tr(P): P=(np.array(P)-o)@R.T+o; return np.c_[P[:,0],-P[:,2],P[:,1]]/10
    hi=[i for i in range(len(s.V)) if s.W[i,B].sum()>.6] # włosy pod kapelusz
    for i in hi:
        p=s.V[i]*10; q=np.array([p[0],p[2],-p[1]]); u=np.clip((q[1]-(y0-.02))/.1,0,1)
        if u>0: d=math.hypot((q[0]-c[0])/rx,(q[2]-c[2])/rz); g=1+(min(1,.84/max(d,1e-6))-1)*u; s.V[i]=[(c[0]+(q[0]-c[0])*g)/10,-(c[2]+(q[2]-c[2])*g)/10,min(q[1],y0+.45)/10]
    for P,nv,m in((Cr,15,'felt'),(Bm,9,'felt'),(lo,9,'felt'),(bd,4,'band')):
        V,F,U=grid(tr(P),n,nv,3,1.5)
        if P is lo: F=[f[::-1] for f in F]; U=[u[::-1] for u in U]
        F=[f[::-1] for f in F]; U=[u[::-1] for u in U]; s.add(V,F,U,m,one(s,len(V),'Bip01 Head'))
def kapelina(s): # kobiecy kapelusz z szerokim rondem, przechylony na jedno oko
    B=[s.B.index(b) for b in s.B if b=='Bip01 Head' or s.under(b,'Bip01 Head')]; hv=s.V[s.W[:,B].sum(1)>.6]; top=hv[:,2].max(); y0=(top-.064)*10; r=hv[np.abs(hv[:,2]*10-y0)<.14]*10; r=np.c_[r[:,0],r[:,2],-r[:,1]]
    c=np.array([(r[:,0].max()+r[:,0].min())/2,0,(r[:,2].max()+r[:,2].min())/2]); rx=(r[:,0].max()-r[:,0].min())/2+.05; rz=(r[:,2].max()-r[:,2].min())/2+.05; n=57; A=[-math.pi/2+2*math.pi*i/(n-1) for i in range(n)]
    def side(a,t,o=1): k=(1-.10*t-.12*t**6)*o; return [c[0]+rx*k*math.cos(a),y0+.66*t,c[2]+rz*k*math.sin(a)]
    Cr=[side(a,t) for t in np.linspace(0,1,9) for a in A]
    for q in(.9,.72,.5,.28,.1,.01):
        for a in A: e=side(a,1); Cr.append([c[0]+(e[0]-c[0])*q,y0+.66+.10*(1-q*q)-.13*gs(math.hypot(e[0]-c[0],e[2]-c[2])*q/rx,0,.42),c[2]+(e[2]-c[2])*q])
    Bm=[]
    for j in range(11):
        t=j/10
        for a in A: w=1+t*(.80+.04*math.sin(a)-.10*max(0,-math.sin(a))); Bm.append([c[0]+rx*w*math.cos(a),y0+.03-.22*t**1.7*(.55+.45*abs(math.sin(a)))+.10*t**3*math.cos(a)-.03*math.sin(t*math.pi)+.02*t*math.sin(3*a+.6),c[2]+rz*w*math.sin(a)])
    lo=[[x,y-.03,z] for x,y,z in Bm]; bd=[side(a,t,o) for t,o in((0,1.02),(.01,1.055),(.30,1.045),(.31,1.0)) for a in A]
    from mathutils import Euler
    R=np.array(Euler((math.radians(1),0,math.radians(-15)),'XYZ').to_matrix()); o=np.array([c[0],y0,c[2]])
    def tr(P): P=(np.array(P)-o)@R.T+o; return np.c_[P[:,0],-P[:,2],P[:,1]]/10
    for i in [i for i in range(len(s.V)) if s.W[i,B].sum()>.6]:
        p=s.V[i]*10; q=np.array([p[0],p[2],-p[1]]); l=(q-o)@R; u=np.clip((l[1]-y0+o[1]*0+0-(-.02)+0)/.1,0,1) if 0 else np.clip((l[1]+.02)/.1,0,1)
        if u>0: d=math.hypot(l[0]/rx,l[2]/rz); g=1+(min(1,.86/max(d,1e-6))-1)*u; l=np.array([l[0]*g,min(l[1],.42),l[2]*g]); q=l@R.T+o; s.V[i]=[q[0]/10,-q[2]/10,q[1]/10]
    for P,nv,m in((Cr,15,'feltw'),(Bm,11,'feltw'),(lo,11,'feltw'),(bd,4,'bandw')):
        V,F,U=grid(tr(P),n,nv,3,1.5); F=[f[::-1] for f in F]; U=[u[::-1] for u in U]
        if P is lo: F=[f[::-1] for f in F]; U=[u[::-1] for u in U]
        s.add(V,F,U,m,one(s,len(V),'Bip01 Head'))
def trench(s,mat='m153_body',zc=.80,zl=.43):
    # wydłużenie poły: podział ścian i przesunięcie dołu
    ck=lambda i:s.M[i]==mat
    col=np.asarray(bpy.data.images.load('/tmp/mh/rbt/m153_body_color.png').pixels[:],np.float32).reshape(2048,2048,4) # do rozpoznania sukna
    def cloth(i): u=np.mean(s.U[i],0); c=col[min(2047,int(u[1]%1*2048)),min(2047,int(u[0]%1*2048))]; return c[0]>c[2]*1.25 and .15<c[0]<.85
    IS=np.zeros(len(s.V),bool); hand=[s.B.index(b) for b in s.B if any(q in b for q in('Hand','Finger','Forearm','Head','Foot','Toe'))]
    for i in range(len(s.F)):
        if ck(i) and cloth(i) and s.V[s.F[i],2].max()<1.12: IS[s.F[i]]=1
    IS&=s.W[:,hand].sum(1)<.1
    zmin=s.V[IS,2].min(); print('dół płaszcza',zmin,IS.sum())
    bm=bmesh.new(); dl=bm.verts.layers.deform.verify(); ul=bm.loops.layers.uv.new('u'); ml=sorted(set(s.M)); fl=bm.verts.layers.int.new('c'); vs=[bm.verts.new(v) for v in s.V]
    for v,w,k in zip(vs,s.W,IS):
        v[fl]=int(k)
        for j in np.nonzero(w)[0]: v[dl][int(j)]=float(w[j])
    for f,u,m in zip(s.F,s.U,s.M):
        try: q=bm.faces.new([vs[i] for i in f])
        except ValueError: continue
        q.material_index=ml.index(m)
        for l,c in zip(q.loops,u): l[ul].uv=c
    for r in range(2):
        E=[e for e in bm.edges if all(v[fl] for v in e.verts) and min(v.co.z for v in e.verts)<zc and abs(e.verts[0].co.z-e.verts[1].co.z)>(.05,.028)[r]]; bmesh.ops.subdivide_edges(bm,edges=E,cuts=1,use_grid_fill=True)
        for v in bm.verts:
            if not v[fl] and v.link_edges and all(o.other_vert(v)[fl] for o in v.link_edges): v[fl]=1
    bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.verts.index_update()
    B=s.B; I=B.index; s.V=np.array([v.co for v in bm.verts]); C=np.array([v[fl] for v in bm.verts],bool); s.W=np.zeros((len(s.V),len(B)))
    for v in bm.verts:
        for j,w in v[dl].items(): s.W[v.index,j]=w
    s.W/=np.maximum(s.W.sum(1,keepdims=True),1e-9); s.F=[[v.index for v in f.verts] for f in bm.faces]; s.U=[[tuple(l[ul].uv) for l in f.loops] for f in bm.faces]; s.M=[ml[f.material_index] for f in bm.faces]; bm.free()
    z=s.V[:,2].copy(); k=C&(z<zc); t=(zc-z[k])/(zc-zmin); s.V[k,2]=zc-t*(zc-zl); c=np.array([s.V[k,0].mean(),s.V[k,1].mean()]); s.V[k,:2]=c+(s.V[k,:2]-c)*(1+.13*t[:,None]**1.1)
    # wagi poły: miednica u góry, uda i trochę łydki niżej
    k=C&(s.V[:,2]<1.0); zz=s.V[k,2]; x=s.V[k,0]; d=np.clip((1.0-zz)/.38,0,1); l=1/(1+np.exp(-x/.035)); W=np.zeros((k.sum(),len(B))); W[:,I('Bip01 Pelvis')]=1-.88*d; W[:,I('Bip01 L Thigh')]=.88*d*l; W[:,I('Bip01 R Thigh')]=.88*d*(1-l); b=np.clip((zz-.95)/.05,0,1)[:,None]; s.W[k]=W*(1-b)+s.W[k]*b
    # nogawki pod płaszczem trochę węższe, żeby nie przebijały
    for sd in 'LR':
        a=np.array(s.rest[I(f'Bip01 {sd} Thigh')].translation); e=np.array(s.rest[I(f'Bip01 {sd} Calf')].translation); q=~C&(s.W[:,I(f'Bip01 {sd} Thigh')]+s.W[:,I(f'Bip01 {sd} Calf')]>.35)&(s.V[:,2]>zl)&(s.V[:,2]<1.0); u=(s.V[q,2]-e[2])/(a[2]-e[2]); ax=e+(a-e)*u[:,None]; f=1-.24*np.clip((s.V[q,2]-zl)/.12,0,1); s.V[q,:2]=ax[:,:2]+(s.V[q,:2]-ax[:,:2])*f[:,None]
    # pasek
    T=BVHTree.FromPolygons(s.V.tolist(),[f for f in s.F if C[f].all()]); n=41; zb=1.055; cy=s.V[C&(np.abs(s.V[:,2]-zb)<.05)][:,1].mean(); P=[]; cx=0
    ring=lambda z,o:[ (lambda a:(lambda h:(np.array(h[0])[:2]+np.array([math.sin(a),-math.cos(a)])*o) if h[0] is not None else None)(T.ray_cast(Vector((math.sin(a)*.6,cy-math.cos(a)*.6,z)),Vector((-math.sin(a),math.cos(a),0)))))(2*math.pi*i/(n-1)) for i in range(n)]
    r=ring(zb,.0); last=np.array([0,cy-.15]); R_=[]
    for q in r: last=q if q is not None else last; R_.append(last)
    R_=np.array(R_); R_[-1]=R_[0]; q=R_-[0,cy]; rad=np.hypot(*q.T); rad=np.maximum(rad,np.maximum(np.roll(rad,1),np.roll(rad,-1)))+.003; rad[-1]=rad[0]; rad=np.convolve(np.r_[rad[-3:-1],rad,rad[1:3]],np.ones(5)/5,'valid'); un=q/np.hypot(*q.T)[:,None]
    for dz,o in((-.024,.002),(-.022,.013),(.022,.013),(.024,.002)): P+=[[un[i,0]*(rad[i]+o),cy+un[i,1]*(rad[i]+o),zb+dz] for i in range(n)]
    V,F,U=grid(P,n,4,4,.2); s.add(V,F,U,'belt',one(s,len(V),'Bip01 Spine'))
    f0=np.array([.0,cy-rad[0]-.017]); bk=[[f0[0]+x*.026,f0[1]+(.004 if abs(x)>.9 else 0),zb+y*.028] for y in(-1,1) for x in(-1,-.3,.3,1)]; V,F,U=grid(bk,4,2); s.add(V,F,U,'band',one(s,len(V),'Bip01 Spine'))
    # postawiony kołnierz
    nk=np.array(s.rest[I('Bip01 Neck')].translation); n=25; P=[]
    for h,o in((-.030,.010),(.012,.017),(.052,.020),(.085,.031),(.083,.036),(.045,.029),(-.01,.03)):
        for i in range(n):
            a=(i/(n-1)-.5)*2*math.radians(142); f=abs(a)/math.radians(142); hh=h if h<0 else h*(1-.40*f**3); rx=.066+o; ry=.070+o; P.append([math.sin(a)*rx*(1+.10*f*f),nk[1]+.004+math.cos(a)*ry*(1.0+.26*(f>.5)*(f-.5)*2)-.012,nk[2]+.035+hh-.055*f*f])
    V,F,U=grid(P,n,7,2,.6); s.add(V,F,U,'belt',one(s,len(V),'Bip01 Spine2')*.7+one(s,len(V),'Bip01 Neck')*.3)
def cast(n):
    D=dict(nadia='Business_Female_02',marek='Male_Adult_05',lena='Female_Adult_04',halski='Male_Adult_03')
    if n in D: return Av(D[n])
    if n=='kania': return Av('Security_Male_01').drop(lambda m,c:'equipment' in m)
    if n=='bruno': s=Av('Business_Male_04'); h=Av('Male_Adult_12'); s.drop(lambda m,c:'head' in m); return s.graft(h,'head')
    if n=='wera': s=Av('Business_Female_03'); h=Av('Female_Adult_07'); s.drop(lambda m,c:'head' in m or 'opacity' in m); s.graft(h,'head'); s.graft(h,'opacity'); kapelina(s); return s
    s=Av('Medical_Male_03'); bad=[i for i in range(len(s.F)) if s.M[i]=='m153_stetoskop' or 'head' in s.M[i] or (np.array(s.U[i])[:,0].min()>.655 and np.array(s.U[i])[:,0].max()<.775 and np.array(s.U[i])[:,1].max()<.075)]; b=set(bad); k=[i for i in range(len(s.F)) if i not in b]; s.F=[s.F[i] for i in k]; s.U=[s.U[i] for i in k]; s.M=[s.M[i] for i in k]
    # długopisy i plakietka: małe luźne części przy kieszonce
    p=list(range(len(s.V)))
    def fd(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    key={}
    for i,v in enumerate(s.V): k=tuple(np.round(v,4)); p[fd(i)]=fd(key.setdefault(k,i))
    for f in s.F:
        for i in f[1:]: p[fd(i)]=fd(f[0])
    R=np.array([fd(i) for i in range(len(p))]); bad=set()
    for r in set(R): 
        q=s.V[R==r]; c=q.mean(0)
        if np.ptp(q,0).max()<.13 and abs(c[0])>.04 and abs(c[0])<.2 and 1.15<c[2]<1.48 and c[1]<0: bad.add(r); print('usuwam',c.round(2),len(q))
    k=[i for i in range(len(s.F)) if R[s.F[i][0]] not in bad]; s.F=[s.F[i] for i in k]; s.U=[s.U[i] for i in k]; s.M=[s.M[i] for i in k]
    trench(s); s.graft(Av('Police_Male_07'),'head',d=(0,.0,.004)); hat(s); return s
def lights(kind=0):
    s=bpy.context.scene
    def L(loc,to,e,c,sz): d=bpy.data.lights.new('a','AREA'); d.energy=e; d.color=c; d.size=sz; o=bpy.data.objects.new('a',d); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
    L((-2.5,-3.5,3),(0,0,1),260,(1,.92,.82),.6); L((3,2,2.4),(0,0,1),160,(.6,.8,1),1); w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=.25
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; n=sys.argv[1]; h=cast(n); print(n,len(h.V),len(h.F),sorted(set(h.M)))
    W=clip('m_walk_neutral_01' if n not in('nadia','lena','wera') else 'f_walk_neutral_01',6); I=clip('m_idle_neutral_01' if n not in('nadia','lena','wera') else 'f_idle_neutral_01',400)
    for i,(P,rz) in enumerate([(I[0],0),(I[0],2.3),(W[0],.7),(W[2],.7),(W[4],-1.2)]): mesh(h,h.pose(P),0,loc=(i*.95,0,0),rz=rz)
    lights(); c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=4.9; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; o.location=(1.9,-6,2.6); o.rotation_euler=(Vector((1.9,0,.93))-o.location).to_track_quat('-Z','Y').to_euler()
    s.render.engine='CYCLES'; s.cycles.samples=16; s.cycles.use_denoising=True; s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('TH','2')); s.render.resolution_x=1500; s.render.resolution_y=640; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.filepath=f'/tmp/mh/k2_{n}.png'; bpy.ops.render.render(write_still=True)
