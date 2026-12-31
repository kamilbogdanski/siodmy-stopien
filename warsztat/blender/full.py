import sys; sys.path.insert(0,'/tmp/mh')
from cast import *
n=sys.argv[1]
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=1; w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.6,1)
for i,r in enumerate((0,.8,1.57,-2.4)): h=cast(n); h.build({},loc=(i*.85,0,0),rot=r)
d=bpy.data.lights.new('l','SUN'); d.energy=3; o=bpy.data.objects.new('l',d); s.collection.objects.link(o); o.rotation_euler=(.8,.3,-.5)
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; c.type='ORTHO'; c.ortho_scale=3.5; o.location=(1.27,-6,.92); o.rotation_euler=(math.pi/2,0,0); s.render.engine='CYCLES'; s.cycles.samples=10; s.cycles.use_denoising=True; s.render.resolution_x=1500; s.render.resolution_y=840; s.render.filepath=f'/tmp/mh/out/full_{n}'+os.environ.get('SH','')+f'.png'; bpy.ops.render.render(write_still=True)
