# rekwizyty z modeli CC0 i CC BY (Objaverse/Sketchfab, spis i autorzy: rekwizyty.json); rek('sofa',x,y,obrót,wysokość lub szerokość)
import bpy,json,os
from mathutils import Vector,Matrix
from math import pi
REK=os.environ.get('REK','/tmp/ob/rek/'); _M={}
def _wczytaj(n,bez=()):
    if n in _M: return _M[n]
    przed=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=REK+n+'.glb'); N=[o for o in bpy.data.objects if o not in przed]; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); S=[]
    for o in N:
        if o.type!='MESH' or any(b in o.name for b in bez) or any(m and m.name in('Podlaha',) for m in o.data.materials): continue
        m=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); m.transform(o.matrix_world); S.append(m)
    for o in N: bpy.data.objects.remove(o,do_unlink=True)
    def wym(m): return [max(v.co[i] for v in m.vertices)-min(v.co[i] for v in m.vertices) for i in range(3)]
    if len(S)>1:   # podłogi i ściany z modelu pokazowego
        L=[wym(m) for m in S]; G=[max(l[i] for l in L) for i in range(3)]; S=[m for m,l in zip(S,L) if not(min(l)<.03*max(l) and sum(l[i]>.97*G[i] for i in range(3))>=2 and len(m.vertices)<400)]
    V=[v.co for m in S for v in m.vertices]; lo=Vector([min(v[i] for v in V) for i in range(3)]); hi=Vector([max(v[i] for v in V) for i in range(3)]); c=Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))
    for m in S: m.transform(Matrix.Translation(-c))
    _M[n]=(S,hi-lo); return _M[n]
def rek(n,x,y,r=0,h=None,w=None,z=0,d=None,ciemniej=1,bez=(),tlt=(0,0),eksport=True,sk=(1,1,1),barwa=None):
    """h: wysokość, w: szerokość (x modelu), d: głębokość (y modelu); r: obrót wokół pionu"""
    S,R=_wczytaj(n,bez); k=h/R.z if h else w/R.x if w else d/R.y; out=[]
    for m in S:
        o=bpy.data.objects.new('rek_'+n,m); bpy.context.collection.objects.link(o); o.scale=(k*sk[0],k*sk[1],k*sk[2]); o.rotation_euler=(tlt[0],tlt[1],r); o.location=(x,y,z); out.append(o)
        if not eksport: EXPORT_SKIP.add(o.name)
        for q in m.materials:
            if q and q.use_nodes and not q.get('ok'):
                q['ok']=1
                for b in q.node_tree.nodes:
                    if b.type=='BSDF_PRINCIPLED':
                        b.inputs['Emission Strength'].default_value=0 if ciemniej<2 else 1
                        i=b.inputs['Base Color']; f=ciemniej if ciemniej<2 else 1; B_=barwa or (f,f,f)
                        if f!=1 or barwa:
                            if i.is_linked:
                                l=i.links[0].from_socket; y_=q.node_tree.nodes.new('ShaderNodeMixRGB'); y_.blend_type='MULTIPLY'; y_.inputs[0].default_value=1; y_.inputs[2].default_value=(*B_,1); q.node_tree.links.new(l,y_.inputs[1]); q.node_tree.links.new(y_.outputs[0],i)
                            else: i.default_value=[v*q_ for v,q_ in zip(i.default_value[:3],B_)]+[1]
    return out

def krz(x,y,r=0,h=9,z=0): return rek('krzeslo2',x,y,r,h=h,z=z,ciemniej=.55)
def dywan(f,w,h,x,y,r=0,fredzle='#b8a888',okragly=False,jasnosc=1):
    """dywan z grubością, falowaniem, splotem i frędzlami na krótszych bokach"""
    g=grid(w,h,imat(f,r=.97,bump=.9,alpha=okragly),lambda a,b,u,t:(a,b,.16+.07*fb(a*.35+x,b*.35+y)),70,50,(x,y,.02),(0,0,r)); nx(g); M=g.data.materials[0]; M.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.25
    for n in M.node_tree.nodes:
        if n.type=='TEX_NOISE': n.inputs['Scale'].default_value=14; tc=M.node_tree.nodes.new('ShaderNodeTexCoord'); M.node_tree.links.new(tc.outputs['Object'],n.inputs[0])
        if n.type=='BUMP': n.inputs['Distance'].default_value=.16
    if fredzle and not okragly:
        m=mat(fredzle,.95); c_,s_=cos(r),sin(r); c=bpy.data.curves.new('fr','CURVE'); c.dimensions='3D'; c.bevel_depth=.05; c.bevel_resolution=1
        for q in(-1,1):
            for i in range(int(h/.42)):
                a=q*w/2; b=-h/2+(i+.5)*.42; e=R(.9,1.5); p=c.splines.new('POLY'); p.points.add(2)
                for k,(u,v,z) in enumerate(((a-q*.1,b,.18),(a+q*e*.5,b+R(-.12,.12),.13),(a+q*e,b+R(-.35,.35),.05))): p.points[k].co=(x+u*c_-v*s_,y+u*s_+v*c_,z,1)
        o=bpy.data.objects.new('fr',c); bpy.context.collection.objects.link(o); c.materials.append(m); nx(o)
def gniazdko(x,y,z=2.6,sciana='x',wlacznik=False):
    """gniazdko albo włącznik: sciana x (tylna, y stałe) lub y (lewa, x stałe)"""
    w=mat('#cfc6b0',.35,bump=.02); d=mat('#15130f',.5); R0=(0,0,0) if sciana=='x' else (0,0,pi/2); f=lambda a,b:(x+a,y-b,z) if sciana=='x' else (x+b,y+a,z)
    nx(box(1.1,.22,1.1,f(0,.05),w,R0,bev=.1)); 
    if wlacznik: nx(box(.5,.2,.7,f(0,.2),w,R0,bev=.06))
    else: [nx(cyl(.09,.1,f(q*.2,.17),d,(pi/2,0,R0[2]),n=10)) for q in(-1,1)]
