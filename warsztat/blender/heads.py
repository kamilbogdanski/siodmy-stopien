
from rb import *
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
C=sys.argv[1].split(',')
for i,n in enumerate(C):
    a=Av(n); print(n,sorted(set(a.M)),len(a.V)); V=a.V-np.array(a.rest[a.B.index('Bip01 Head')].translation); mesh(a,V,1,loc=(i%5*.42,0,-(i//5)*.5))
def L(loc,to,e,c,sz): d=bpy.data.lights.new('a','AREA'); d.energy=e; d.color=c; d.size=sz; o=bpy.data.objects.new('a',d); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
L((-2,-3,2),(.8,0,0),160,(1,.93,.84),.4); L((3.5,1.5,1),(.8,0,0),60,(.6,.8,1),1); w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=.15
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=2.1; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; o.location=(.84,-4,.05-.25*(len(C)>5)); o.rotation_euler=(math.pi/2,0,0)
s.render.engine='CYCLES'; s.cycles.samples=24; s.cycles.use_denoising=True; s.render.resolution_x=1750; s.render.resolution_y=420*(1+(len(C)>5)); s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.filepath='/tmp/mh/heads.png'; bpy.ops.render.render(write_still=True)
