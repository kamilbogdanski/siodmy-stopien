import sys; sys.path.insert(0,'/tmp/mh')
from h2 import *
from lib import srgb
import cv2
V=sys.argv[1]; Q=int(sys.argv[2]); SPP=int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=srgb('#26303a'); b.inputs[1].default_value=.05 if V=='cien' else .16
h=human2('tomasz','m_idle_neutral_01',0,(0,0,0),-.52,lambda a,P:(turn(a,P,'Bip01 Head',(0,0,1),-10),turn(a,P,'Bip01 Head',(1,0,0),5)),2,1); z=wpoint(h,'Bip01 Head').z+.05; bpy.context.view_layer.update()
def L(t,loc,to,e,c,sz,ang=0):
    d=bpy.data.lights.new('l',t); d.energy=e; d.color=srgb(c)[:3]
    if t=='SPOT': d.spot_size=math.radians(ang); d.spot_blend=.5; d.shadow_soft_size=sz
    else: d.size=sz
    o=bpy.data.objects.new('l',d); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
L('AREA',(1.25,.8,z+.5),(0,0,z),74,'#bfe0ff',.35); L('AREA',(-1.2,1.0,z+.35),(0,0,z),16,'#ff5a78',.3)
if V=='swiatlo': L('SPOT',(-1.55,-1.9,z+.78),(0,0,z+.02),400,'#ffe9cc',.03,26); L('AREA',(-.7,-2.6,z-.35),(0,0,z+.05),5.5,'#ffdcb4',.5)
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; o.location=(0,-3,z+.02); o.rotation_euler=(Vector((.12,0,z+.045))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=150; c.sensor_width=36; c.dof.use_dof=True; c.dof.aperture_fstop=1.6; c.dof.focus_distance=2.88
r=s.render; r.engine='CYCLES'; s.cycles.samples=SPP; s.cycles.use_denoising=True; r.resolution_x,r.resolution_y=1600,900; r.resolution_percentage=Q; r.film_transparent=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.3; r.threads_mode='FIXED'; r.threads=2; r.filepath=f'/tmp/mh/film/t_{V}.png'; bpy.ops.render.render(write_still=True)
im=cv2.imread(r.filepath,-1); m=im[...,:3].astype(np.float32); g=m@np.array([.114,.587,.299],np.float32); m=g[...,None]+(m-g[...,None])*.8; m=m+.3*(m-cv2.GaussianBlur(m,(0,0),1.3)); cv2.imwrite(r.filepath,np.dstack([np.clip(m,0,255).astype(np.uint8),im[...,3]])); print('OK',V,flush=True)
