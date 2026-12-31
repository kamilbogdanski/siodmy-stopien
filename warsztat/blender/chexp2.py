# eksport postaci: siatka + atlas (kolor z cieniem kontaktowym, mapa normalnych) wypalony w Cycles
import sys; sys.path.insert(0,'/tmp/mh')
src=open('/tmp/mh/chexp.py').read(); exec(src[:src.index('def tcol')])
import cv2,time
n=sys.argv[1]; NV=int(sys.argv[2]); TX=int(sys.argv[3]); t0=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; h=cast(n); G=pose_mats(h.v,arms(h.v,**h.ak)); fv,fu=h.faces(); obs=[]
for nm,p,q,fc,fuv,uv,mt,sb in [['body',h.v[:NB],W[:NB],fv,fu,UV,h.skin,1]]+h.parts:
    if nm.startswith('eyelash'): continue
    p2=bl(skin(p,q,G)); me=bpy.data.meshes.new(nm); me.from_pydata(p2.tolist(),[],[list(map(int,f)) for f in fc]); u=me.uv_layers.new(name='u0'); u.data.foreach_set('uv',uv[np.array([i for f in fuv for i in f])].astype(np.float32).ravel()); me.materials.append(mt); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.update()
    ob=bpy.data.objects.new(nm,me); s.collection.objects.link(ob); Q=q@RM
    for i,k in enumerate(K):
        g=ob.vertex_groups.new(name=k)
        for j in np.nonzero(Q[:,i]>.02)[0]: g.add([int(j)],float(Q[j,i]),'REPLACE')
    used=np.zeros(len(p),bool); used[np.array([i for f in fc for i in f])]=1
    if not used.all(): bpy.context.view_layer.objects.active=ob; ob.select_set(True); import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b,geom=[v for v in b.verts if not v.link_faces],context='VERTS'); b.to_mesh(me); b.free(); ob.select_set(False)
    if nm in('skirt','collar','hat','hatband','pagon'):
        c=p2.mean(0); d=sum(f.area*((f.center.x-c[0])*f.normal.x+(f.center.y-c[1])*f.normal.y+(.0 if nm in('skirt','collar') else (f.center.z-c[2])*f.normal.z)) for f in me.polygons)
        if d<0: me.flip_normals()
    obs.append(ob)
    # mocniejsze fałdy, żeby były widoczne z daleka
    if mt.use_nodes:
        for N in mt.node_tree.nodes:
            if N.type=='BUMP' and N.inputs['Distance'].default_value>.01: N.inputs['Strength'].default_value=min(1,N.inputs['Strength'].default_value*.95)
            if N.type=='NORMAL_MAP': N.inputs['Strength'].default_value*=1.4
tot=sum(len(o.data.vertices) for o in obs)
big=[o for o in obs if len(o.data.vertices)>400]; rest=tot-sum(len(o.data.vertices) for o in big); r=min(1,(NV-rest)/max(1,tot-rest))
for o in big:
    head=o.name.startswith(('body','short','toigo_inv','rehman')); k=min(1,r*(1.5 if head else .9)); d=o.modifiers.new('d','DECIMATE'); d.ratio=k; d.use_collapse_triangulate=True
    bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='d')
for o in obs: o.select_set(True)
bpy.context.view_layer.objects.active=obs[0]; bpy.ops.object.join(); ob=bpy.context.view_layer.objects.active; me=ob.data
at=me.uv_layers.new(name='at'); me.uv_layers.active=at; at.active_render=False; me.uv_layers['u0'].active_render=True
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.25,island_margin=.002,correct_aspect=False,scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
me=ob.data; at=me.uv_layers['at']; zmax=max(v.co.z for v in me.vertices)
# głowa i dłonie dostają więcej miejsca w atlasie
uvs=np.empty(len(me.loops)*2,np.float32); at.data.foreach_get('uv',uvs); uvs=uvs.reshape(-1,2)
par=list(range(len(me.vertices)*1)); lv=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',lv); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
ls=np.empty(len(me.polygons),int); lt=ls.copy(); me.polygons.foreach_get('loop_start',ls); me.polygons.foreach_get('loop_total',lt); mi=np.empty(len(me.polygons),int); me.polygons.foreach_get('material_index',mi)
key={}; pid=np.zeros(len(me.polygons),int); pr=list(range(len(me.polygons)))
def fd(a):
    while pr[a]!=a: pr[a]=pr[pr[a]]; a=pr[a]
    return a
for f in range(len(pr)):
    for l in range(ls[f],ls[f]+lt[f]):
        k=(int(lv[l]),round(float(uvs[l,0]),5),round(float(uvs[l,1]),5)); g=key.get(k)
        if g is None: key[k]=f
        else: pr[fd(f)]=fd(g)
isl={}
for f in range(len(pr)): isl.setdefault(fd(f),[]).append(f)
sk=[i for i,m in enumerate(me.materials) if m.name.startswith(('skin','eye'))]
for F in isl.values():
    L=np.concatenate([np.arange(ls[f],ls[f]+lt[f]) for f in F]); z=co[lv[L],2].mean(); c=uvs[L].mean(0); k=1.0
    if mi[F[0]] in sk: k=2.0 if z>zmax-.42 else 1.25
    elif z<.75: k=.72
    uvs[L]=c+(uvs[L]-c)*k
at.data.foreach_set('uv',uvs.ravel()); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=.004,rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
s.render.engine='CYCLES'; s.cycles.samples=12; s.render.threads_mode='FIXED'; s.render.threads=2; w=bpy.data.worlds.new('w'); s.world=w; w.light_settings.distance=.09
me=ob.data; me.uv_layers.active=me.uv_layers['at']; me.uv_layers['u0'].active_render=True; im={}
for m in me.materials:
    if not m.use_nodes: m.use_nodes=True
    N=m.node_tree.nodes; t=N.new('ShaderNodeTexImage'); t.name='BAKE'; I=N['Principled BSDF'].inputs; I['Metallic'].default_value=0; I['Subsurface Weight'].default_value=0
for k in('c','n','ao'):
    i=bpy.data.images.new(k,TX,TX,float_buffer=(k!='c')); i.colorspace_settings.name='sRGB' if k=='c' else 'Non-Color'; im[k]=i
    for m in me.materials: q=m.node_tree.nodes['BAKE']; q.image=i; m.node_tree.nodes.active=q; [setattr(x,'select',x==q) for x in m.node_tree.nodes]
    s.render.bake.margin=6; s.cycles.samples=dict(c=4,n=4,ao=24)[k]
    if k=='c': s.render.bake.use_pass_direct=False; s.render.bake.use_pass_indirect=False; s.render.bake.use_pass_color=True
    bpy.ops.object.bake(type=dict(c='DIFFUSE',n='NORMAL',ao='AO')[k],uv_layer='at')
def px(i): a=np.empty(TX*TX*4,np.float32); i.pixels.foreach_get(a); return a.reshape(TX,TX,4)[::-1,:,:3]
C=np.clip(px(im['c']),0,1); A_=cv2.GaussianBlur(px(im['ao']).mean(2),(0,0),1.6*TX/1024)[...,None]; C=C*(.30+.70*np.clip(A_*1.15,0,1)); b=cv2.GaussianBlur(C,(0,0),1.2); C=np.clip(C+.5*(C-b),0,1)
cv2.imwrite(f'/tmp/mh/rooms/tx_{n}_c.png',(C[...,::-1]*255).astype(np.uint8)); cv2.imwrite(f'/tmp/mh/rooms/tx_{n}_n.png',(np.clip(px(im['n']),0,1)[...,::-1]*255).astype(np.uint8))
# siatka: rozcięcie na szwach atlasu, wspólne normalne
me.calc_loop_triangles(); T=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('loops',T); uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers['at'].data.foreach_get('uv',uv); uv=uv.reshape(-1,2); lv=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',lv); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)*10; no=np.empty(len(me.vertices)*3); me.vertices.foreach_get('normal',no); no=no.reshape(-1,3)
u16=np.round(np.clip(uv,0,1)*65535).astype(np.uint16); ky=np.c_[lv,u16.astype(int)]; _,fi,inv=np.unique(ky,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); vi=lv[fi]; P=co[vi]; T=inv[T]; nv=len(fi)
si=np.zeros((nv,4),np.uint8); sw=np.zeros((nv,4),np.uint8); vg=[]; gm=[K.index(g.name) for g in ob.vertex_groups]
for v in me.vertices:
    g=sorted(((x.weight,gm[x.group]) for x in v.groups),reverse=True)[:4]; t=sum(a for a,_ in g) or 1; vg.append([(b,round(a/t*255)) for a,b in g])
for i,v in enumerate(vi):
    for j,(b,a) in enumerate(vg[v]): si[i,j]=b; sw[i,j]=a
lo,hi=P.min(0),P.max(0); J3=[]
for k in K: q=G[BI[k]]@np.append(h.v[J[k+'____head']].mean(0),1); J3.append((bl(q[None,:3])[0]*10).round(3).tolist())
assert nv<65536
open(f'/tmp/mh/rooms/cx_{n}.bin','wb').write(np.round((P-lo)/(hi-lo)*65535).astype('<u2').tobytes()+u16[fi].astype('<u2').tobytes()+T.astype('<u2').tobytes()+si.tobytes()+sw.tobytes()+np.round(no[vi]*127).astype(np.int8).tobytes())
json.dump(dict(nv=nv,nf=len(T),lo=lo.tolist(),hi=hi.tolist(),bones=K,par=[KEEP[k] for k in K],j=J3),open(f'/tmp/mh/rooms/cx_{n}.json','w')); print('OK',n,tot,nv,len(T)//3,round(time.time()-t0,1),flush=True)
