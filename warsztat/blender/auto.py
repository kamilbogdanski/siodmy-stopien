# Samochód detektywa na ulicy Nadbrzeżnej. Modele z Objaverse/Sketchfab, licencja CC BY 4.0, przemalowane na czarny, mokry lakier:
#   airflow: "Chrysler Airflow inspired 1930s Sedan", Libau Media (570e5f9d0c9749f8833685c7d7cfc881)
#   buick:   "1957 Buick Roadmaster", everhard (0d9970501be04580aa016dd608253ec3)
import bpy, math, os
from mathutils import Vector
MODELE=dict(airflow=dict(plik='/tmp/ob/airflow.glb',przod=-1,bez=('Circle',),lakier=('paint_blue','paint_black'),drugi=(),chrom=('chrome','metal'),tyl=('tail_light',),przednie=('headlight',),szklo=('Glass',),opony=('tyre',),wnetrze=('fabric','wood')),
  buick=dict(plik='/tmp/ob/roadm57.glb',przod=1,bez=(),lakier=('body',),drugi=('bodyx',),chrom=('chrome','silver'),tyl=('glass_r',),przednie=(),szklo=('glass',),opony=('white',),wnetrze=('inter',)))
def _bs(m): return next((q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'),None) if m and m.use_nodes else None
def samochod(loc,ktory='airflow',kier=-1,dl=45):
    """kier -1: przodem w stronę -x. Zwraca obiekty modelu."""
    M=MODELE[ktory]; a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=M['plik']); n=[o for o in bpy.data.objects if o not in a]
    for o in list(n):
        if o.name.startswith(M['bez'] or ('#',)): n.remove(o); bpy.data.objects.remove(o)
    bpy.context.view_layer.update(); V=[o.matrix_world@Vector(c) for o in n if o.type=='MESH' for c in o.bound_box]; lo=Vector([min(v[i] for v in V) for i in range(3)]); hi=Vector([max(v[i] for v in V) for i in range(3)])
    k=dl/(hi.y-lo.y); e=bpy.data.objects.new('auto',None); bpy.context.scene.collection.objects.link(e); c=(lo+hi)/2
    for o in n:
        if o.parent is None: o.parent=e; o.matrix_parent_inverse.translation=-Vector((c.x,c.y,lo.z))
    e.scale=(k,)*3; e.rotation_euler=(0,0,math.pi/2*(1 if M['przod']*kier<0 else -1)); e.location=loc; maluj(n,M); return n
def maluj(n,M):
    for m in {m for o in n if o.type=='MESH' for m in o.data.materials if m}:
        b=_bs(m)
        if not b: continue
        N=m.node_tree.nodes; L=m.node_tree.links; jest=lambda k:m.name.split('.')[0] in M[k] or any(len(q)>5 and m.name.startswith(q) for q in M[k])
        def st(**d):
            for k,v in d.items():
                k=k.replace('_',' ')
                for l in list(b.inputs[k].links): L.remove(l)
                b.inputs[k].default_value=v
        if jest('lakier') or jest('drugi'):
            dr=jest('drugi'); st(Base_Color=(.07,.014,.014,1) if dr else (.006,.008,.012,1),Metallic=.5,Coat_Weight=1,Coat_Roughness=.03,Alpha=1)
            t=N.new('ShaderNodeTexCoord'); g=N.new('ShaderNodeNewGeometry'); q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=.35; q.inputs['Detail'].default_value=9; r=N.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=.14; r.inputs['To Max'].default_value=.44; L.new(g.outputs['Position'],q.inputs[0]); L.new(q.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Roughness'])
            v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=3.2; c=N.new('ShaderNodeMapRange'); c.inputs['From Max'].default_value=.33; c.inputs['To Min'].default_value=1; c.inputs['To Max'].default_value=0; u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.35; u.inputs['Distance'].default_value=.1; L.new(g.outputs['Position'],v.inputs[0]); L.new(v.outputs[0],c.inputs[0]); L.new(c.outputs[0],u.inputs['Height']); L.new(u.outputs[0],b.inputs['Coat Normal'])
        elif jest('chrom'): st(Base_Color=(.62,.6,.57,1),Metallic=1,Roughness=.13)
        elif jest('tyl'): st(Base_Color=(.3,.005,.003,1),Metallic=0,Emission_Color=(1,.03,.015,1),Emission_Strength=16)
        elif jest('przednie'): st(Emission_Color=(1,.78,.5,1),Emission_Strength=30)
        elif jest('szklo'): st(Base_Color=(.012,.016,.018,1),Roughness=.03,Metallic=0,Alpha=.82)
        elif jest('opony') and not b.inputs['Base Color'].links: st(Base_Color=(.17,.16,.145,1),Metallic=0,Roughness=.7)
        elif jest('wnetrze'): st(Base_Color=(.03,.018,.012,1),Metallic=0,Roughness=.6)
