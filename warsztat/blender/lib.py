import bpy, sys, math, random, time, os
from math import pi, sin, cos, radians as rad
from mathutils import Vector, noise, Matrix
D='/tmp/bl/'
def srgb(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(4); MC.clear()
    s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; world(.02)
MC={}
def world(v,c='#6f93b5'):
    b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=srgb(c); b.inputs[1].default_value=v
def mat(c, r=.6, m=0, bump=0, scale=8, var=.0, rvar=.0, kind='noise', emit=0, coat=0, sss=0, trans=0, stretch=None, wet=0, c2=None, sheen=0, alpha=1, ior=1.45, detail=8):
    """zasadowy materiał: kolor z szumem, nierówna chropowatość, mikrorelief"""
    k=str((c,r,m,bump,scale,var,rvar,kind,emit,coat,sss,trans,stretch,wet,c2,sheen,alpha,detail))
    if k in MC: return MC[k]
    M=bpy.data.materials.new('m'); M.use_nodes=True; N=M.node_tree.nodes; L=M.node_tree.links; B=N['Principled BSDF']; I=B.inputs
    I['Base Color'].default_value=srgb(c); I['Roughness'].default_value=r; I['Metallic'].default_value=m; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.08; I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior; I['Alpha'].default_value=alpha
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(1,.3,.15); I['Subsurface Scale'].default_value=.08
    if sheen: I['Sheen Weight'].default_value=sheen; I['Sheen Roughness'].default_value=.4
    if emit: I['Emission Color'].default_value=srgb(c); I['Emission Strength'].default_value=emit
    if bump or var or rvar or c2:
        tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); L.new(tc.outputs['Object'],mp.inputs[0]); mp.inputs['Scale'].default_value=stretch or (1,1,1); mp.inputs['Location'].default_value=(random.random()*9,3,1)
        if kind=='wood':
            n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale*.55; n.inputs['Detail'].default_value=11; n.inputs['Roughness'].default_value=.68; n.inputs['Distortion'].default_value=.35; out=n.outputs[0]
        elif kind=='weave':
            a=N.new('ShaderNodeTexWave'); b=N.new('ShaderNodeTexWave'); b.bands_direction='Y'; x=N.new('ShaderNodeMath'); x.operation='MULTIPLY'
            for q in (a,b): q.inputs['Scale'].default_value=scale; q.inputs['Distortion'].default_value=1.2; L.new(mp.outputs[0],q.inputs[0])
            L.new(a.outputs[1],x.inputs[0]); L.new(b.outputs[1],x.inputs[1]); n=None; out=x.outputs[0]
        else:
            n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; n.inputs['Roughness'].default_value=.65; out=n.outputs[0]
        if n: L.new(mp.outputs[0],n.inputs[0])
        g=N.new('ShaderNodeTexNoise'); g.inputs['Scale'].default_value=1.7; g.inputs['Detail'].default_value=9; g.inputs['Roughness'].default_value=.7; L.new(tc.outputs['Object'],g.inputs[0])
        if var or c2:
            R=N.new('ShaderNodeValToRGB'); a=srgb(c); b=srgb(c2) if c2 else tuple(x*(1-var) for x in a[:3])+(1,)
            R.color_ramp.elements[0].color=b; R.color_ramp.elements[1].color=a; R.color_ramp.elements[0].position=.35; R.color_ramp.elements[1].position=.65; L.new(out if kind=='wood' else g.outputs[0],R.inputs[0])
            if kind=='wood' :
                mx=N.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.6; L.new(R.outputs[0],mx.inputs[1]); L.new(g.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],I['Base Color'])
            else: L.new(R.outputs[0],I['Base Color'])
        if rvar:
            q=N.new('ShaderNodeMapRange'); q.inputs[1].default_value=.35; q.inputs[2].default_value=.65; q.inputs[3].default_value=max(.03,r-rvar); q.inputs[4].default_value=min(1,r+rvar); L.new(g.outputs[0],q.inputs[0]); L.new(q.outputs[0],I['Roughness'])
        if bump:
            b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=min(1,bump); b.inputs['Distance'].default_value=.05*max(1,bump); L.new(out,b.inputs['Height']); L.new(b.outputs[0],I['Normal'])
    MC[k]=M; return M
def imat(f, r=.6, emit=0, bump=.0, alpha=False, m=0, coat=0, tint=1):
    M=bpy.data.materials.new(f); M.use_nodes=True; N=M.node_tree.nodes; L=M.node_tree.links; B=N['Principled BSDF']; t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+('' if '/' in f else 'tex/')+f+'.png',check_existing=True); t.extension='EXTEND'
    B.inputs['Roughness'].default_value=r; B.inputs['Metallic'].default_value=m; B.inputs['Coat Weight'].default_value=coat; B.inputs['Coat Roughness'].default_value=.06; L.new(t.outputs[0],B.inputs['Base Color'])
    if emit: L.new(t.outputs[0],B.inputs['Emission Color']); B.inputs['Emission Strength'].default_value=emit
    if alpha: L.new(t.outputs[1],B.inputs['Alpha'])
    if bump:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; n.inputs['Detail'].default_value=8; b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.06; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],B.inputs['Normal'])
    return M
def fin(o,m,bev=0,sm=True,sub=0,par=None):
    o.data.materials.clear(); o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    if sm:
        for p in o.data.polygons: p.use_smooth=True
        if bev: o.modifiers.new('w','WEIGHTED_NORMAL')
    if par: o.parent=par
    return o
def box(w,d,h,loc,m,rot=(0,0,0),bev=.02,par=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=(w,d,h); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,m,bev,par=par)
def cyl(r,h,loc,m,rot=(0,0,0),bev=.01,n=48,r2=None,par=None):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=h,location=loc,rotation=rot); return fin(bpy.context.object,m,bev,par=par)
def ball(r,loc,m,sc=(1,1,1),rot=(0,0,0),par=None,n=32):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=n,ring_count=n//2,rotation=rot); o=bpy.context.object; o.scale=sc; return fin(o,m,par=par)
def mesh(v,f,m,sm=True,uv=None,**k):
    me=bpy.data.meshes.new('x'); me.from_pydata(v,[],f); me.update(); o=bpy.data.objects.new('x',me); bpy.context.collection.objects.link(o)
    if uv:
        U=me.uv_layers.new()
        for l in me.loops: U.data[l.index].uv=uv[l.vertex_index]
    return fin(o,m,sm=sm,**k)
def lathe(p,m,loc=(0,0,0),n=64,par=None,sc=(1,1,1),sub=1,rot=(0,0,0)):
    v=[(r*cos(2*pi*i/n),r*sin(2*pi*i/n),z) for r,z in p for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(p)-1) for i in range(n)]
    o=mesh(v,f,m,par=par,sub=sub); o.location=loc; o.scale=sc; o.rotation_euler=rot; return o
def tube(P,r,m,cyc=False,res=3):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; c.use_fill_caps=True; c.resolution_u=16; s=c.splines.new('NURBS' if res>1 else 'POLY'); s.points.add(len(P)-1); s.use_endpoint_u=True; s.order_u=3; s.use_cyclic_u=cyc
    for q,p in zip(s.points,P): q.co=(*p,1)
    o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); c.materials.append(m); return o
def grid(w,h,m,fn=None,nx=60,ny=60,loc=(0,0,0),rot=(0,0,0),par=None):
    v=[];uv=[]
    for j in range(ny+1):
        for i in range(nx+1):
            u,t=i/nx,j/ny; x,y=(u-.5)*w,(t-.5)*h; v.append(fn(x,y,u,t) if fn else (x,y,0)); uv.append((u,t))
    f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    o=mesh(v,f,m,uv=uv,par=par); o.location=loc; o.rotation_euler=rot; return o
def decal(f,w,h,loc,rot=(pi/2,0,0),par=None,**k): return grid(w,h,imat(f,**k),nx=1,ny=1,loc=loc,rot=rot,par=par)
def emat(c,s): return mat(c,emit=s)
def look(o,t): o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def area(loc,to,e,c='#ffffff',s=1,sy=None):
    d=bpy.data.lights.new('a','AREA'); d.energy=e; d.color=srgb(c)[:3]; d.size=s
    if sy: d.shape='RECTANGLE'; d.size_y=sy
    o=bpy.data.objects.new('a',d); bpy.context.collection.objects.link(o); o.location=loc; look(o,to); return o
def torch(loc,to,e,ang=30,c='#eef4ff',blend=.55,r=.05):
    d=bpy.data.lights.new('s','SPOT'); d.energy=e; d.color=srgb(c)[:3]; d.spot_size=rad(ang*1.25); d.spot_blend=blend; d.shadow_soft_size=r; o=bpy.data.objects.new('s',d); bpy.context.collection.objects.link(o); o.location=loc; look(o,to); return o
def cam(loc,to,lens=50,fs=2.8,res=(960,1200),focus=None,exp=0,roll=0,tgt=.6):
    global TGT; TGT=tgt
    d=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',d); s=bpy.context.scene; s.collection.objects.link(o); s.camera=o; o.location=loc; look(o,to); o.rotation_euler.rotate_axis('Z',rad(roll)); d.lens=lens; d.sensor_width=36; d.sensor_fit='AUTO'; d.dof.use_dof=True; d.dof.aperture_fstop=fs/10; d.dof.focus_distance=(Vector(focus or to)-o.location).length; s.render.resolution_x,s.render.resolution_y=res; s.view_settings.exposure=exp
def drops(n,fn,smin=.012,smax=.05,flat=.45,axis='y'):
    m=mat('#ffffff',.02,trans=1,ior=1.33)
    o0=ball(1,(0,0,-900),m,n=14); me=o0.data
    for _ in range(n):
        p=fn(); r=smin+(smax-smin)*random.random()**3; e=1+random.random()*.6; o=bpy.data.objects.new('d',me); bpy.context.collection.objects.link(o); o.location=p; o.scale=[r*q for q in ((1,flat,e) if axis=='y' else (1,e,flat))]
def fb(x,y,z=0,o=5): return noise.fractal(Vector((x,y,z)),1,2,o)
STEEL=lambda:mat('#9aa3aa',.34,1,bump=.1,scale=60,rvar=.07,stretch=(.03,1,1)); DARK=lambda:mat('#15181b',.45,0,bump=.1,scale=40,rvar=.15)
WOOD=lambda c='#6b3f22',c2='#2e180b',s=5,st=(.12,1,1),r=.38:mat(c,r,0,bump=.18,scale=s,kind='wood',c2=c2,rvar=.12,stretch=st)
PLASTER=lambda c='#59626b':mat(c,.85,0,bump=.5,scale=3.2,var=.35,rvar=.1,detail=12)
def table(c='#6b3f22',c2='#2e180b',z=0,size=40): 
    for i in range(-3,4): box(size,2.35,.4,(0,i*2.4,z-.2),WOOD(c,c2,4,(.1,1,1)),bev=.03)
def person(x,y,z=0,h=17.5,rot=0,coat='#20262e',skin='#b08a74',hair='#17130f',arms=1,skirt=0,hood=0,sit=0,long=1):
    e=bpy.data.objects.new('p',None); bpy.context.collection.objects.link(e); e.location=(x,y,z); e.rotation_euler=(0,0,rot); e.scale=(h/17.5,)*3
    fab=mat(coat,.9,0,bump=.4,scale=14,var=.3,sheen=.3); sk=mat(skin,.5,sss=.3,bump=.1,scale=20); hr=mat(hair,.5,bump=.8,scale=22,stretch=(3,3,.3))
    b0=0 if sit else 7.2; T=[(2.3,b0+3),(2.0,b0+4.2),(2.35,b0+6),(2.45,b0+7),(1.9,b0+7.9),(.85,b0+8.4),(.62,b0+8.8)]
    if long and not sit: T=[(2.9,4.5),(2.6,6.6)]+T
    if sit: T=[(2.6,-.2),(2.5,1.5)]+T
    lathe(T,fab,par=e,sc=(1,.62,1),sub=2); lathe([(.62,b0+8.2),(.58,b0+9.4)],sk,par=e)
    ball(1.02,(0,-.12,b0+10.2),sk,(.86,1,1.2),par=e); ball(1.09,(0,.16,b0+10.45),hr,(.9,1.02,1.12),par=e); ball(.17,(0,-1.13,b0+10.0),sk,(.8,1.2,1.4),par=e); [ball(.2,(q*.36,-.98,b0+10.3),mat('#2a1a14',.6),(1.2,.6,.6),par=e) for q in (-1,1)]; ball(.2,(0,-1.02,b0+9.55),mat('#7a4038',.5),(1.7,.5,.4),par=e)
    if hood: lathe([(1.9,b0+8),(1.55,b0+9.2),(1.6,b0+10.6),(1.25,b0+11.6),(.6,b0+12),(.05,b0+12.1)],fab,par=e,sub=2)
    if arms:
        for q in (-1,1):
            P=[(q*1.75,0,b0+7.1),(q*2.7,.1,b0+5),(q*2.5,-.5 if not sit else -1.6,b0+2.6),(q*2.3,-.8 if not sit else -3.4,b0+.6 if not sit else b0+2.5)]; t=tube(P,.62,fab); t.parent=e; ball(.5,P[-1],sk,par=e)
    if not sit:
        for q in (-1,1): t=tube([(q*.95,0,7.6),(q*1,0,4),(q*1.05,.05,.5)],.72,mat('#14161a',.9,bump=.3)); t.parent=e; box(1.1,2.6,.8,(q*1.05,-.5,.4),mat('#08090a',.3),bev=.3,par=e)
    return e
GL={'P':[[0,0,0,4,2,4,2,2,0,2]],'A':[[0,0,0,3,1,4,2,3,2,0],[0,1.7,2,1.7]],'M':[[0,0,0,4,1,2.3,2,4,2,0]],'I':[[1,0,1,4]],'E':[[2,4,0,4,0,0,2,0],[0,2,1.6,2],[1.7,0,1.3,-.6,1.9,-.9]],'C':[[2,3.3,1.3,4,.6,4,0,3.4,0,.6,.6,0,1.3,0,2,.7],[.9,4.5,1.5,5.1]]}
