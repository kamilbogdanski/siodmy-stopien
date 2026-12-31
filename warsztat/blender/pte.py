import sys,time; sys.path.insert(0,'/tmp/mh')
from cast import *
LENS=float(sys.argv[4]) if len(sys.argv)>4 else 150; OF=sys.argv[5].split(',') if len(sys.argv)>5 else []; names=sys.argv[1].split(','); Q=int(sys.argv[2]); SPP=int(sys.argv[3])
def area(loc,to,e,c,s):
    d=bpy.data.lights.new('a','AREA'); d.energy=e; d.color=srgb(c)[:3]; d.size=s; o=bpy.data.objects.new('a',d); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
for n in names:
    t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=srgb('#0a1a22'); w.node_tree.nodes['Background'].inputs[1].default_value=.35
    h=cast(n); h.build({'head':(4,-14,0),'neck01':(0,-8,0)},rot=.35); hd=h.joint('head'); z=hd.z
    area((-.9,-1.0,z+.5),(0,0,z),26,'#ffd9a8',.35); area((1.1,.7,z+.3),(0,0,z-.05),60,'#19e0c8',.6); area((-1.1,.8,z+.1),(0,0,z-.1),34,'#ff4a7a',.5)
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; o.location=(0,-2.6,z+.13); o.rotation_euler=(Vector((0,0,z+.085))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=LENS; c.sensor_width=36
    s.render.engine='CYCLES'; s.cycles.samples=SPP; s.cycles.use_denoising=True; s.render.resolution_x=640; s.render.resolution_y=800; s.render.resolution_percentage=Q; s.render.film_transparent=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.threads_mode='FIXED'; s.render.threads=2; s.render.filepath=f'/tmp/mh/out/{os.environ.get("PRE","p_")}{n}.png'; bpy.ops.render.render(write_still=True); print('OK',n,round(time.time()-t,1),flush=True)
