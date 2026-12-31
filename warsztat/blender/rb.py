# postacie Microsoft Rocketbox (MIT): wczytanie, materiały, ruch
import bpy,os,re,sys,math,numpy as np,time
from mathutils import Matrix,Vector,Quaternion
RB='/root/microsoft/microsoft-rocketbox/Assets/'
def fbx(p):
    a=set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=p,use_anim=True,ignore_leaf_bones=False,automatic_bone_orientation=False); return [o for o in bpy.data.objects if o not in a]
def dirof(n):
    for g in('Adults','Professions','Children'):
        d=f'{RB}Avatars/{g}/{n}/'
        if os.path.exists(d+'Export'): return d
def avatar(n):
    d=dirof(n); L=fbx(d+f'Export/{n}.fbx'); arm=[o for o in L if o.type=='ARMATURE'][0]; ms=[o for o in L if o.type=='MESH']; return arm,ms,d+'Textures/'
def anim(n):
    for k in('static','xy','xyz'):
        p=f'{RB}Animations/all_animations_max_motextr_{k}/{n}.max.fbx'
        if os.path.exists(p): L=fbx(p); return [o for o in L if o.type=='ARMATURE'][0],L

def on(M): # macierz bez skali
    M=Matrix(M); l,r,_=M.decompose(); return Matrix.Translation(l)@r.to_matrix().to_4x4()
class Av:
    """siatka + kości w metrach, w pozie spoczynkowej; przód = -Y"""
    def __init__(s,n):
        a0=set(bpy.data.objects); arm,ms,s.t=avatar(n); s.n=n; m=ms[0]; me=m.data; mw=np.array(m.matrix_world)
        s.B=[b.name for b in arm.data.bones]; s.par=[s.B.index(b.parent.name) if b.parent else -1 for b in arm.data.bones]
        s.rest=[on(arm.matrix_world@b.matrix_local) for b in arm.data.bones]
        v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); s.V=(np.c_[v,np.ones(len(v))]@mw.T)[:,:3]
        g={x.index:s.B.index(x.name) for x in m.vertex_groups if x.name in s.B}; s.W=np.zeros((len(v),len(s.B)))
        for i,x in enumerate(me.vertices):
            for q in x.groups:
                if q.group in g: s.W[i,g[q.group]]+=q.weight
        s.W/=np.maximum(s.W.sum(1,keepdims=True),1e-9); uv=me.uv_layers[0].data; s.F=[]; s.U=[]; s.M=[]
        for p in me.polygons: s.F.append(list(p.vertices)); s.U.append([tuple(uv[l].uv) for l in p.loop_indices]); s.M.append(me.materials[p.material_index].name.split('.')[0])
        for o in set(bpy.data.objects)-a0: bpy.data.objects.remove(o)
    def drop(s,f): # usuń ściany spełniające f(materiał, środek)
        k=[i for i in range(len(s.F)) if not f(s.M[i],s.V[s.F[i]].mean(0))]; s.F=[s.F[i] for i in k]; s.U=[s.U[i] for i in k]; s.M=[s.M[i] for i in k]; return s
    def add(s,V,F,U,M,W): n=len(s.V); s.V=np.vstack([s.V,V]); s.W=np.vstack([s.W,W]); s.F+=[[i+n for i in f] for f in F]; s.U+=U; s.M+=[M]*len(F) if isinstance(M,str) else M; return s
    def graft(s,h,key,at='Bip01 Neck',d=(0,0,0),sc=1): # przeszczep części (głowy) z innej postaci
        k=[i for i in range(len(h.F)) if key in h.M[i]]; p=np.array(s.rest[s.B.index(at)].translation); q=np.array(h.rest[h.B.index(at)].translation); W=np.zeros((len(h.V),len(s.B)))
        for j,b in enumerate(h.B):
            if b in s.B: W[:,s.B.index(b)]=h.W[:,j]
        for b in h.B: # kości twarzy bierzemy z dawcy głowy
            if 'Bip01 Head' in b or h.under(b,'Bip01 Head'):
                M=h.rest[h.B.index(b)].copy(); M.translation=Vector((np.array(M.translation)-q)*sc+p+np.array(d)); s.rest[s.B.index(b)]=M
        s.add((h.V-q)*sc+p+np.array(d),[h.F[i] for i in k],[h.U[i] for i in k],[h.M[i] for i in k],W); s.tx=getattr(s,'tx',{}); 
        for i in k: s.tx[h.M[i]]=h.t
        return s
    def under(s,b,a):
        i=s.B.index(b)
        while i>=0:
            if s.B[i]==a: return True
            i=s.par[i]
        return False
    def pose(s,P): # P: {kość: lokalny kwaternion}, 'root': (dx,dy,dz)
        G=[]; D=[]
        for i,b in enumerate(s.B):
            pr=s.par[i]; L=s.rest[i] if pr<0 else s.rest[pr].inverted()@s.rest[i]
            if b in P: L=Matrix.Translation(L.translation)@P[b].to_matrix().to_4x4()
            if pr<0 and 'root' in P: L.translation=Vector((0,0,s.rest[i].translation.z))+Vector(P['root'])
            G.append(L if pr<0 else G[pr]@L); D.append(np.array(G[i]@s.rest[i].inverted()))
        s.G=dict(zip(s.B,G)); h=np.c_[s.V,np.ones(len(s.V))]; return np.einsum('vb,bij,vj->vi',s.W,np.array(D),h)[:,:3]
def rot(P,b,x=0,y=0,z=0): # dodatkowy obrót kości w jej układzie, stopnie
    from mathutils import Euler; P[b]=P.get(b,Quaternion())@Euler([math.radians(q) for q in(x,y,z)]).to_quaternion(); return P
def clip(n,step=1): # nagrany ruch -> lista póz; kwaterniony lokalne wszystkich kości
    a0=set(bpy.data.objects); a,L=anim(n); s=bpy.context.scene; f0,f1=map(int,a.animation_data.action.frame_range); R=[]; B=[b for b in a.pose.bones if 'Nub' not in b.name]
    for f in range(f0,f1+1,step):
        s.frame_set(f); mw=a.matrix_world.copy(); M={b.name:on(mw@b.matrix) for b in B}; P={}
        for b in B:
            q=b.parent
            P[b.name]=(M[b.name] if q is None else M[q.name].inverted()@M[b.name]).to_quaternion()
        r=M['Bip01 Pelvis'].translation; P['_p']=tuple(r); R.append(P)
    r0=np.mean([p['_p'] for p in R],0)
    for p in R: p['raw']=p['_p']
    for o in set(bpy.data.objects)-a0: bpy.data.objects.remove(o)
    return R
def mat_rb(name,t,sss=.0,hsv=None,tint=None,rough=.62,nrm=1.0,px=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; k=nt.links.new
    def T(kind,cs):
        for f in(os.path.join('/tmp/mh/rbt',f'{name}_{kind}.png'),t+f'{name}_{kind}.tga'):
            if os.path.exists(f): n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(f,check_existing=True); n.image.colorspace_settings.name=cs; return n
    c=T('color','sRGB'); n=T('normal','Non-Color'); s=T('specular','Non-Color')
    if c: k(c.outputs[0],b.inputs['Base Color']); 
    if c and ('opacity' in name or 'glasses' in name): k(c.outputs[1],b.inputs['Alpha'])
    if n: q=nt.nodes.new('ShaderNodeNormalMap'); q.inputs[0].default_value=nrm; k(n.outputs[0],q.inputs[1]); k(q.outputs[0],b.inputs['Normal'])
    if s: r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=0; r.inputs[2].default_value=.6; r.inputs[3].default_value=.72; r.inputs[4].default_value=.36; k(s.outputs[0],r.inputs[0]); k(r.outputs[0],b.inputs['Roughness'])
    if not s: b.inputs['Roughness'].default_value=.95 if name[:4]=='felt' else .8; b.inputs['Sheen Weight'].default_value=.3 if name[:4]=='felt' else 0; b.inputs['Specular IOR Level'].default_value=.2
    if name in('felt','feltw','belt'):
        z=nt.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=260; z.inputs['Detail'].default_value=3; u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.22 if name[:4]=='felt' else .06; u.inputs['Distance'].default_value=.002; k(z.outputs[0],u.inputs['Height']); k(u.outputs[0],b.inputs['Normal'])
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(1,.35,.2); b.inputs['Subsurface Scale'].default_value=.006
    return m
def mesh(s,V,sub=0,loc=(0,0,0),rz=0,sc=1,name='postac'):
    me=bpy.data.meshes.new(name); me.from_pydata(V.tolist(),[],s.F); u=me.uv_layers.new(name='u0'); u.data.foreach_set('uv',np.array([c for f in s.U for c in f],np.float32).ravel()); ns=sorted(set(s.M)); 
    for n in ns: me.materials.append(getattr(s,'mats',{}).get(n) or mat_rb(n,getattr(s,'tx',{}).get(n,s.t),sss=.25 if 'head' in n else 0))
    me.polygons.foreach_set('material_index',[ns.index(m) for m in s.M]); me.polygons.foreach_set('use_smooth',[True]*len(s.F)); me.validate(); me.update(); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(0,0,rz); o.scale=(sc,)*3
    if sub: d=o.modifiers.new('s','SUBSURF'); d.levels=d.render_levels=sub
    return o
def aim(s,P,b,child,d): # skieruj kość tak, by jej dziecko leżało w kierunku d (układ modelu)
    s.pose(P); G=s.G; cur=(G[child].translation-G[b].translation).normalized(); R=cur.rotation_difference(Vector(d).normalized()); pr=s.B[s.par[s.B.index(b)]]; P[b]=G[pr].to_quaternion().inverted()@(R@G[b].to_quaternion()); return P
def turn(s,P,b,axis,deg): # obrót kości wokół osi świata
    s.pose(P); G=s.G; R=Quaternion(Vector(axis),math.radians(deg)); pr=s.B[s.par[s.B.index(b)]]; P[b]=G[pr].to_quaternion().inverted()@(R@G[b].to_quaternion()); return P
