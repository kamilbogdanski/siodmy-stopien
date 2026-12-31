# fotografia z jubileuszu: Halski pokazuje mankiet ze spinką, w tle goście
from h2 import *
from lib import srgb
n=sys.argv[1]; bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[1].default_value=.35
def fn(a,P):
    if n=='halski': aim(a,P,'Bip01 L UpperArm','Bip01 L Forearm',(.46,-.20,-.86)); aim(a,P,'Bip01 L Forearm','Bip01 L Hand',(.42,-.50,.62)); aim(a,P,'Bip01 L Hand','Bip01 L Finger2',(.30,-.42,.80))
h=human2(n,'f_idle_neutral_01' if n=='nadia' else 'm_idle_neutral_01',0,(0,0,0),0,fn,2,1)
if n=='halski':
    p=wpoint(h,'Bip01 L Hand'); print('dłoń',p); open('/tmp/mh/out/dlon.txt','w').write(f'{p.x-.012} {p.z-.034}'); bpy.ops.mesh.primitive_uv_sphere_add(radius=.0065,location=p+Vector((-.012,-.036,-.034))); m=bpy.data.materials.new('g'); m.use_nodes=True; q=m.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value=(1,.95,.8,1); q.inputs['Emission Color'].default_value=(1,.95,.8,1); q.inputs['Emission Strength'].default_value=1.5; q.inputs['Metallic'].default_value=1; bpy.context.object.data.materials.append(m)
def L(loc,to,e,sz): d=bpy.data.lights.new('l','AREA'); d.energy=e; d.size=sz; o=bpy.data.objects.new('l',d); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
L((-1.2,-2.6,2.6),(0,0,1.3),120,.5); L((1.6,.8,2.2),(0,0,1.4),60,.5)
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=1.52; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; o.location=(0,-4,1.24); o.rotation_euler=(math.pi/2,0,0)
r=s.render; r.engine='CYCLES'; s.cycles.samples=16; s.cycles.use_denoising=True; r.resolution_x,r.resolution_y=1240,940; r.film_transparent=True; r.threads_mode='FIXED'; r.threads=2; r.filepath=f'/tmp/mh/out/G_{n}.png'; bpy.ops.render.render(write_still=True); print('OK',n)
