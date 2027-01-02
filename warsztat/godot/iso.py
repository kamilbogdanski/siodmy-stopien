# lokacje: rzut izometryczny, 1 jednostka = 10 cm; render + albedo + bryły zastępcze dla silnika
import sys; sys.path.insert(0,'/tmp/mh')
exec(open('/tmp/mh/lib.py').read())
import numpy as np, json, cv2
BRASS=lambda:mat('#9a7a3a',.25,1,rvar=.1)
AZ,EL=45,38; ROOM={}; LIGHTS=[]; EXPORT_SKIP=set(); GLOWS=[]
R=random.uniform
def nx(o): EXPORT_SKIP.add(o.name); return o                      # nie eksportuj do silnika
def neon(P,c,e=26,r=.16,light=0,fr=None):
    o=tube(P,r,emat(c,e),res=1); nx(o)
    if light: m=[sum(p[k] for p in P)/len(P) for k in range(3)]; pl(m,c,light,.6)
    return o
def pl(loc,c,e,s=.5,exp=1,glow=0):
    d=bpy.data.lights.new('p','POINT'); d.energy=e; d.color=srgb(c)[:3]; d.shadow_soft_size=s; o=bpy.data.objects.new('p',d); bpy.context.collection.objects.link(o); o.location=loc; LIGHTS.append([*[round(x,2) for x in loc],c,e]) if exp else 0
    if glow: GLOWS.append((loc,c,glow))
    return o
def al(loc,to,e,c,s,sy=None,exp=1):
    o=area(loc,to,e,c,s,sy); o.visible_camera=False; o.visible_glossy=bool(exp); LIGHTS.append([*[round(x,2) for x in loc],c,e]) if exp else 0; return o
def haze(loc,c,k): GLOWS.append((loc,c,k))
def tex(f,w,h,loc,rot,**k): return nx(decal('n_'+f,w,h,loc,rot,**k))
def dirt(c,c2,r=.5,scale=1.2,bump=.35,rv=.25,m=0,coat=0,bs=14):
    """powierzchnia z plamami, zaciekami i nierówną wilgocią"""
    k='dirt'+str((c,c2,r,scale,bump,rv,m,coat,bs))
    if k in MC: return MC[k]
    M=bpy.data.materials.new('d'); M.use_nodes=True; N=M.node_tree.nodes; L=M.node_tree.links; I=N['Principled BSDF'].inputs; I['Metallic'].default_value=m; I['Coat Weight'].default_value=coat
    tc=N.new('ShaderNodeTexCoord'); ns=[]
    for s,d in ((scale*.12,12),(scale*.6,9),(bs*.1,6)):
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=s; n.inputs['Detail'].default_value=d; n.inputs['Roughness'].default_value=.68; L.new(tc.outputs['Object'],n.inputs[0]); ns.append(n)
    q=N.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].color=srgb(c2); q.color_ramp.elements[1].color=srgb(c); q.color_ramp.elements[0].position=.38; q.color_ramp.elements[1].position=.62; L.new(ns[0].outputs[0],q.inputs[0])
    x=N.new('ShaderNodeMixRGB'); x.blend_type='MULTIPLY'; x.inputs[0].default_value=.55; L.new(q.outputs[0],x.inputs[1]); y=N.new('ShaderNodeValToRGB'); y.color_ramp.elements[0].position=.36; y.color_ramp.elements[1].position=.58; y.color_ramp.elements[0].color=(.22,.22,.22,1); L.new(ns[1].outputs[0],y.inputs[0]); L.new(y.outputs[0],x.inputs[2]); L.new(x.outputs[0],I['Base Color'])
    g=N.new('ShaderNodeMapRange'); g.inputs[1].default_value=.35; g.inputs[2].default_value=.65; g.inputs[3].default_value=max(.05,r-rv); g.inputs[4].default_value=min(1,r+rv); L.new(ns[0].outputs[0],g.inputs[0]); L.new(g.outputs[0],I['Roughness'])
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.12; L.new(ns[2].outputs[0],b.inputs['Height']); L.new(b.outputs[0],I['Normal']); M['mx']=x.name; MC[k]=M; return M
def tiles(c1,c2,s=2,r=.25,gap=.03,dirt_=.6):
    M=bpy.data.materials.new('t'); M.use_nodes=True; N=M.node_tree.nodes; L=M.node_tree.links; I=N['Principled BSDF'].inputs; tc=N.new('ShaderNodeTexCoord')
    b=N.new('ShaderNodeTexBrick'); b.offset=0; b.squash=1; b.inputs['Color1'].default_value=(1,1,1,1); b.inputs['Color2'].default_value=(.7,.7,.7,1); b.inputs['Mortar'].default_value=(0,0,0,1); b.inputs['Scale'].default_value=1; b.inputs['Mortar Size'].default_value=gap; b.inputs['Brick Width'].default_value=s; b.inputs['Row Height'].default_value=s; L.new(tc.outputs['Object'],b.inputs[0])
    c=N.new('ShaderNodeTexChecker'); c.inputs['Color1'].default_value=srgb(c1); c.inputs['Color2'].default_value=srgb(c2); c.inputs['Scale'].default_value=1/s; mp=N.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(0,0,.013); L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],c.inputs[0])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.09; n.inputs['Detail'].default_value=13; n.inputs['Roughness'].default_value=.7; L.new(tc.outputs['Object'],n.inputs[0]); q=N.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].position=.36; q.color_ramp.elements[1].position=.6; v=1-dirt_; q.color_ramp.elements[0].color=(v*.9,v,v*.8,1); L.new(n.outputs[0],q.inputs[0])
    a=N.new('ShaderNodeMixRGB'); a.blend_type='MULTIPLY'; a.inputs[0].default_value=1; L.new(c.outputs[0],a.inputs[1]); L.new(b.outputs[0],a.inputs[2]); e=N.new('ShaderNodeMixRGB'); e.blend_type='MULTIPLY'; e.inputs[0].default_value=1; L.new(a.outputs[0],e.inputs[1]); L.new(q.outputs[0],e.inputs[2]); L.new(e.outputs[0],I['Base Color'])
    g=N.new('ShaderNodeMapRange'); g.inputs[1].default_value=.38; g.inputs[2].default_value=.6; g.inputs[3].default_value=min(1,r+.45); g.inputs[4].default_value=r; L.new(n.outputs[0],g.inputs[0]); L.new(g.outputs[0],I['Roughness'])
    u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.5; u.inputs['Distance'].default_value=.08; L.new(b.outputs[0],u.inputs['Height']); L.new(u.outputs[0],I['Normal']); return M
# ── rekwizyty ──
def bottle(x,y,z=0,h=3,c='#1f5a34',lie=None):
    r=h*.13; g=mat(c,.08,trans=.7,coat=.6); return lathe([(0,0),(r,0),(r*1.02,h*.1),(r,h*.55),(r*.4,h*.72),(r*.36,h*.97),(r*.45,h),(0,h)],g,(x,y,z+(r if lie is not None else 0)),n=14,rot=(0,pi/2,lie) if lie is not None else (0,0,0))
def glass(x,y,z,h=1.1,c='#cfe9e4'): return lathe([(0,.1),(h*.3,0),(h*.38,h),(h*.34,h),(h*.27,.15)],mat(c,.05,trans=.8),(x,y,z),n=12)
def chair(x,y,r=0,c='#20262a',seat='#7a2a2c',fall=0):
    e=bpy.data.objects.new('ch',None); bpy.context.collection.objects.link(e); e.location=(x,y,0 if not fall else 2.2); e.rotation_euler=(pi/2*fall,0,r); m=mat(c,.3,.7,rvar=.1); s=dirt(seat,'#1a0c0c',.45,2)
    box(4.2,4,.7,(0,0,4.4),s,bev=.3,par=e); b=box(4.2,.6,4.4,(0,2.0,7.6),s,(-.14,0,0),bev=.28,par=e)
    for q in (-1,1): t=tube([(q*1.8,-1.7,0),(q*1.8,-1.7,4.1),(q*1.8,1.7,4.2),(q*1.7,2.3,8.6)],.16,m,res=1); t.parent=e; t=tube([(q*1.8,1.9,0),(q*1.8,1.2,4.1)],.16,m,res=1); t.parent=e
    return e
def stool(x,y,h=6.8,c='#8a2f30'): cyl(1.6,.8,(x,y,h),dirt(c,'#1c0a0a',.4,2),bev=.25,n=24); cyl(.22,h,(x,y,h/2),STEEL(),n=12); cyl(1.4,.3,(x,y,.15),STEEL(),n=24); nx(tube([(x+1.1*cos(a),y+1.1*sin(a),2.2) for a in [i*pi/6 for i in range(12)]],.1,STEEL(),cyc=True))
def rtable(x,y,r=5.2,h=7.4,c='#ffe28a',lamp='#fff1c0',e=16):
    cyl(r,.45,(x,y,h),dirt('#2a3a3a','#101818',.22,2,coat=.5),bev=.15,n=64); neon([(x+r*1.0*cos(a),y+r*1.0*sin(a),h+.12) for a in [i*2*pi/64 for i in range(65)]],c,e,.12); lathe([(2.2,0),(1.4,1),(1,h*.7),(1.6,h)],mat('#23292c',.4,.6),(x,y,0),n=24); lathe([(1.9,0),(1.7,.7),(1.1,.9),(1.05,.6)],STEEL(),(x,y,h+.2),n=24); cyl(1.05,.1,(x,y,h+1.0),emat(lamp,14),n=24); pl((x,y,h+3.2),lamp,420,1)
def bench(x,y,w,d=5,rot=0,c='#26443f',back=1):
    e=bpy.data.objects.new('b',None); bpy.context.collection.objects.link(e); e.location=(x,y,0); e.rotation_euler=(0,0,rot); m=dirt(c,'#0c1614',.4,2); box(w,d,3.4,(0,0,1.7),mat('#15191b',.5,.4),bev=.2,par=e); n=int(w/1.1)
    for i in range(n): box(1.0,d*.94,1.2,(-w/2+(i+.5)*w/n,0,4),m,bev=.35,par=e)
    if back:
        for i in range(n): box(1.0,1.2,5.6,(-w/2+(i+.5)*w/n,d/2-.4,6.6),m,(-.1,0,0),bev=.35,par=e)
    return e
def poster(f,loc,rot,w=6,h=8.6,frame='#c9d4d6',e=1.6):
    """świetlna rama: rot = 0 ściana tylna (y), 1 ściana lewa (x)"""
    x,y,z=loc
    if rot==0: box(w+.9,.5,h+.9,(x,y,z),mat('#101416',.3,.6),bev=.3); tex(f,w,h,(x,y-.28,z),(pi/2,0,0),emit=e,r=.1,coat=1); neon([(x-w/2-.25,y-.35,z-h/2),(x-w/2-.25,y-.35,z+h/2)],frame,10,.08)
    else: box(.5,w+.9,h+.9,(x,y,z),mat('#101416',.3,.6),bev=.3); tex(f,w,h,(x+.28,y,z),(pi/2,0,pi/2),emit=e,r=.1,coat=1); neon([(x+.35,y-w/2-.25,z-h/2),(x+.35,y-w/2-.25,z+h/2)],frame,10,.08)
def crate(x,y,z=0,w=5,d=4,h=4,r=0,c='#5a4630'): e=box(w,d,h,(x,y,z+h/2),dirt(c,'#241a10',.7,2),(0,0,r),bev=.12); [box(w+.1,d+.1,.35,(x,y,z+h*k),mat('#2e2418',.7),(0,0,r),bev=.05) for k in (.1,.9)]; return e
def pipe(P,r=.35,c='#5a4a3c'): return tube(P,r,mat(c,.4,.6,bump=.2,scale=8,rvar=.15,var=.3),res=1)
def cable(P,r=.09): return nx(tube(P,r,mat('#08090a',.5)))
def papers(n,x0,x1,y0,y1,z=.03):
    for i in range(n): w=R(1.3,2.2); nx(grid(w,w*1.35,mat(random.choice(['#c9c2ae','#b3ab93','#8fa3a0','#c4a58c']),.85),lambda a,b,u,t:(a,b,.12*fb(a+i,b)),6,6,(R(x0,x1),R(y0,y1),z+.05),(0,0,R(0,6.3))))
def bottles(n,x0,x1,y,z,h=(1.8,3)):
    for i in range(n): bottle(x0+(x1-x0)*(i+.5)/n+R(-.1,.1),y+R(-.2,.2),z,R(*h),random.choice(['#1f5a34','#6a3414','#2a4a6a','#7a5a1a','#4a1420','#8a9a90']))
def wall(axis,a,b,p,h,m,t=1.4,holes=(),base='#1a2224',baseh=0,trim=1):
    """axis 'x': ściana tylna wzdłuż x przy y=p; 'y': lewa wzdłuż y przy x=p; holes: (od,do,z0,z1)"""
    def bx(u0,u1,z0,z1,mm,dt=0,off=0):
        if u1-u0<.05 or z1-z0<.05: return
        if axis=='x': box(u1-u0,t+dt,z1-z0,((u0+u1)/2,p+t/2-off,(z0+z1)/2),mm,bev=.05)
        else: box(t+dt,u1-u0,z1-z0,(p-t/2+off,(u0+u1)/2,(z0+z1)/2),mm,bev=.05)
    E=sorted({a,b,*[q for o in holes for q in o[:2]]})
    for u0,u1 in zip(E,E[1:]):
        H=[o for o in holes if o[0]<=u0 and o[1]>=u1]
        if not H: bx(u0,u1,0,h,m)
        else: bx(u0,u1,0,H[0][2],m); bx(u0,u1,H[0][3],h,m)
        if baseh and (not H or H[0][2]>=baseh): bx(u0,u1,0,baseh,dirt(base,'#070a0a',.4,2),.3,.1)
    if trim: bx(a,b,h,h+.5,mat('#0c0f10',.5),.8)
def human(n,pose={},loc=(0,0,0),rot=0,sub=1):
    from cast import cast; h=cast(n); h.build(pose,loc,rot,sub,scale=10); [nx(o) for o in h.obs]; return h
SIT={'upperleg01.L':(-84,0,-6),'upperleg01.R':(-84,0,6),'lowerleg01.L':(86,0,0),'lowerleg01.R':(86,0,0),'lowerarm01.L':(-60,0,0),'lowerarm01.R':(-60,0,0),'upperarm01.L':(-28,0,-36),'upperarm01.R':(-28,0,36)}
def isocam(cx,cy,cz,w,res):
    """w: szerokość kadru w jednostkach"""
    s=bpy.context.scene; d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=w if res[0]>=res[1] else w*res[1]/res[0]; o=bpy.data.objects.new('c',d); s.collection.objects.link(o); s.camera=o; a,e=rad(AZ),rad(EL); v=Vector((sin(a)*cos(e),-cos(a)*cos(e),sin(e))); o.location=Vector((cx,cy,cz))+v*400; o.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler(); d.clip_end=1200; s.render.resolution_x,s.render.resolution_y=res; ROOM.update(c=[cx,cy,cz],w=w,res=res)
def proj(p):
    s=bpy.context.scene; o=s.camera; bpy.context.view_layer.update(); q=o.matrix_world.inverted()@Vector(p); W=ROOM['w']; r=ROOM['res']; return (q.x/W+.5)*r[0],(.5-q.y/W*r[0]/r[1])*r[1]
def export(n):
    """niskopoligonowa kopia sceny: głębia, cienie i latarka w silniku"""
    V=[];F=[]; dg=0
    for o in bpy.context.scene.objects:
        if o.type not in('MESH','CURVE') or o.name in EXPORT_SKIP: continue
        if o.type=='CURVE':
            if o.data.bevel_depth<.13: continue
            o.data.bevel_resolution=0; o.data.resolution_u=3; me=o.to_mesh()
        else: me=o.data
        nv=len(me.vertices)
        if nv==0: continue
        M=np.array(o.matrix_world); v=np.empty(nv*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        if np.ptp(v,0).max()<.9: continue
        if nv>500:
            c=o.copy(); c.data=o.data.copy(); c.modifiers.clear(); bpy.context.collection.objects.link(c); m=c.modifiers.new('d','DECIMATE'); m.ratio=max(.02,260/nv); dp=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(c.evaluated_get(dp)); bpy.data.objects.remove(c); nv=len(me.vertices); v=np.empty(nv*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        me.calc_loop_triangles(); t=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('vertices',t); F.append(t+sum(len(q) for q in V)); V.append(v)
    V=np.concatenate(V); F=np.concatenate(F); return V,F
def render(n,scale=.5,spp=24,th=4,exposure=0,world_=(.03,'#23404a'),fast=0):
    s=bpy.context.scene; world(*world_); t=time.time(); bpy.context.view_layer.update()
    if not fast:
        V,F=export(n); lo=V.min(0); hi=V.max(0); q=np.round((V-lo)/(hi-lo)*65535).astype('<u2'); os.makedirs('/tmp/mh/rooms',exist_ok=True); open(f'/tmp/mh/rooms/{n}.bin','wb').write(q.tobytes()+F.astype('<u4' if len(V)>65535 else '<u2').tobytes()); ROOM.update(nv=len(V),nf=len(F),lo=lo.tolist(),hi=hi.tolist(),lights=LIGHTS); json.dump(ROOM,open(f'/tmp/mh/rooms/{n}.json','w')); print('bryły',len(V),len(F)//3)
        for o in s.objects:
            if o.type=='CURVE': o.data.bevel_resolution=4; o.data.resolution_u=16
    s.render.engine='CYCLES'; c=s.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.max_bounces=6; c.sample_clamp_indirect=4; c.sample_clamp_direct=12; s.render.threads_mode='FIXED'; s.render.threads=th; s.render.resolution_percentage=int(scale*100); s.render.film_transparent=False
    vl=bpy.context.view_layer; vl.use_pass_diffuse_color=True; vl.use_pass_z=True; vl.use_pass_normal=True; s.use_nodes=True; nt=s.node_tree; nt.nodes.clear(); rl=nt.nodes.new('CompositorNodeRLayers'); fo=nt.nodes.new('CompositorNodeOutputFile'); fo.base_path='/tmp/mh/rooms/'; fo.format.file_format='OPEN_EXR'; fo.format.color_depth='16'; fo.file_slots.clear()
    for a,b in (('Image',n+'_i_'),('DiffCol',n+'_a_'),('Depth',n+'_z_'),('Normal',n+'_n_')): fo.file_slots.new(b); nt.links.new(rl.outputs[a],fo.inputs[b])
    cp=nt.nodes.new('CompositorNodeComposite'); nt.links.new(rl.outputs[0],cp.inputs[0]); bpy.ops.render.render(); print('render',round(time.time()-t,1),flush=True)
    def rd(k):
        im=bpy.data.images.load(f'/tmp/mh/rooms/{n}_{k}_0001.exr',check_existing=False); im.colorspace_settings.name='Linear Rec.709' if k not in 'zn' else 'Non-Color'; w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); return a.reshape(h,w,4)[::-1,:,:3].copy()
    I=rd('i'); Al=rd('a'); h,w=I.shape[:2]; k=w/ROOM['w']           # piksele na jednostkę
    hi=np.clip(I-.9,0,14); B=np.zeros_like(I)
    for sg,g in ((.35,.30),(1.1,.16),(3.2,.10),(8,.06)): B+=cv2.GaussianBlur(hi,(0,0),max(.6,sg*k))*g
    H=np.zeros_like(I); yy,xx=np.mgrid[0:h:4,0:w:4].astype(np.float32); nz=cv2.resize(np.random.default_rng(3).random((14,20)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); nz=.75+.5*nz
    for loc,c,g in GLOWS:
        px,py=[q*w/ROOM['res'][0] for q in proj(loc)]; d=np.hypot(xx-px,(yy-py)*1.15)/k; f=cv2.resize(np.exp(-(d/11)**1.35),(w,h)); H+=f[...,None]*np.array(srgb(c)[:3],np.float32)*g
    np.savez_compressed(f'/tmp/mh/rooms/{n}_norm.npz',n=rd('n').astype(np.float16))
    solid=(Al.sum(2)+I.sum(2)>.012)[...,None]; solid=cv2.GaussianBlur(solid.astype(np.float32),(0,0),k*1.2)[...,None]
    I=I+B+H*nz[...,None]*(.25+.75*solid); out=bpy.data.images.new('o',w,h,float_buffer=True); a=np.ones((h,w,4),np.float32); a[...,:3]=I; out.colorspace_settings.name='Linear Rec.709'; out.pixels.foreach_set(a[::-1].ravel())
    np.savez_compressed(f'/tmp/mh/rooms/{n}_hdr.npz',i=(I*2**exposure).astype(np.float16),bloom=((B)*2**exposure).astype(np.float16)); json.dump(dict(ekspozycja=exposure),open(f'/tmp/mh/rooms/{n}_eks.json','w'))
    s.use_nodes=False; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=exposure; s.render.image_settings.file_format='PNG'; out.save_render(f'/tmp/mh/rooms/{n}.png',scene=s)
    g=np.clip(Al,0,1)**(1/2.2); cv2.imwrite(f'/tmp/mh/rooms/{n}_alb.png',(g[...,::-1]*255).astype(np.uint8)); print('OK',n,round(time.time()-t,1),flush=True)
NAV=dict(top=lambda x,y:14,start=(0,0),step=2.5)
def nav(n,x0,x1,y0,y1,start,top=14,rad_=1.6,mur=()):
    """siatka chodzenia: podłoga z promienia w dół, a przejście między polami tylko tam, gdzie nic nie stoi na wysokości kolan, pasa i głowy.
    mur: dodatkowe prostokąty (x0,x1,y0,y1), na które nie wolno wejść"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); sc=bpy.context.scene; W=int(x1-x0)+1; H=int(y1-y0)+1; Z=np.full((H,W),99.); f=top if callable(top) else (lambda x,y:top)
    for j in range(H):
        for i in range(W):
            ok,l,*_=sc.ray_cast(dg,Vector((x0+i+.03,y0+j+.03,f(x0+i,y0+j))),Vector((0,0,-1)))
            if ok: Z[j,i]=l.z
    S=np.zeros((H,W),bool); X=np.zeros((H,W),bool); q=[(int(start[1]-y0),int(start[0]-x0))]; S[q[0]]=1
    for a,b,c,d in mur: X[max(0,int(c-y0)):int(d-y0)+1,max(0,int(a-x0)):int(b-x0)+1]=1
    def mur_(a,b,c,d):
        p=Vector((x0+b+.03,y0+a+.03,0)); v=Vector((d-b,c-a,0)); z=max(Z[a,b],Z[c,d])
        return any(sc.ray_cast(dg,p+Vector((0,0,z+h)),v,distance=1.0)[0] for h in (3,7.5,12)) or any(sc.ray_cast(dg,p+v+Vector((0,0,z+h)),-v,distance=1.0)[0] for h in (3,7.5,12))
    while q:
        a,b=q.pop()
        for c,d in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
            if 0<=c<H and 0<=d<W and not X[c,d] and Z[c,d]<90 and abs(Z[c,d]-Z[a,b])<=2.6:
                if mur_(a,b,c,d): X[c,d]=1; continue
                if not S[c,d]: S[c,d]=1; q.append((c,d))
    S&=~X; k=int(np.ceil(rad_)); E=cv2.erode(S.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,2*k+1)),borderValue=0)
    ROOM['nav']=dict(x=x0,y=y0,w=W,h=H,z=[round(max(0.,float(Z[j,i])),1) if E[j,i] else -1 for j in range(H) for i in range(W)]); print('nav',n,int(E.sum()),flush=True)
def go(n,fn,people=None,**k):
    fn(); q=float(sys.argv[1]) if len(sys.argv)>1 else .4
    if len(sys.argv)>3 and people: people()
    render(n,q,int(sys.argv[2]) if len(sys.argv)>2 else 16,**k)
def start():
    reset(); LIGHTS.clear(); GLOWS.clear(); EXPORT_SKIP.clear()
exec(open('/tmp/mh/rek.py').read())
