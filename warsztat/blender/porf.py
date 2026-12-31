import sys,time; sys.path.insert(0,'/tmp/mh')
from cast import *
import cv2
def area(loc,to,e,c,s):
    d=bpy.data.lights.new('a','AREA'); d.energy=e; d.color=srgb(c)[:3]; d.size=s; o=bpy.data.objects.new('a',d); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
C=dict(tomasz=('#ffe0b8','#19d8d0','#ff4a7a',-.5,(5,-16,0)),nadia=('#ffd8a8','#ff9a40','#5a8aff',-.42,(8,-8,4)),marek=('#8ea6c4','#2ab0ff','#2ab0ff',-.3,(2,-6,0)),lena=('#ffe0d0','#ff3a98','#19d8d0',-.28,(2,-10,-4)),bruno=('#ffd8a0','#19e0a8','#ff4a4a',-.38,(6,-10,3)),halski=('#fff0d8','#ffb040','#2ac8ff',-.5,(-4,-18,-2)))
Q=int(sys.argv[2]); SPP=int(sys.argv[3])
for n in sys.argv[1].split(','):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=srgb('#1a3a48'); b.inputs[1].default_value=.55
    k,r1,r2,rot,hp=C[n]; h=cast(n); P={'head':hp,'neck01':(2,0,0),'upperarm01.R':(-12,0,38)}
    P.update({'upperarm01.R':(-2,0,44),'upperarm01.L':(-24,0,-40),'lowerarm01.L':(-85,-20,-35),'head':(0,4,0)}); rot=.12
    h.build(P,rot=rot); z=h.joint('head').z; hd=h.joint('head')
    area((-1.3,-1.5,z+.55),(0,0,z+.02),44,k,.5); area((-.2,-2.2,z-.4),(0,0,z-.1),9,k,1); area((1.1,.7,z+.35),(0,0,z),95,r1,.5); area((-1.1,.9,z+.2),(0,0,z-.1),60,r2,.5)
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; big=n=='bruno'; o.location=(0,-3,z-.02); o.rotation_euler=(Vector((0,0,z-.26))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=84; c.sensor_width=36
    s.render.engine='CYCLES'; s.cycles.samples=SPP; s.cycles.use_denoising=True; s.render.resolution_x=760; s.render.resolution_y=950; s.render.resolution_percentage=Q; s.render.film_transparent=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.25; s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('TH','2')); f=f'/tmp/mh/out/RF_{n}.png'; s.render.filepath=f; bpy.ops.render.render(write_still=True)
    im=cv2.imread(f,cv2.IMREAD_UNCHANGED); a=im[...,3:].astype(np.float32)/255; c3=im[...,:3]; k5=cv2.edgePreservingFilter(c3,flags=1,sigma_s=14*Q/100,sigma_r=.16).astype(np.float32); m=k5*.72+c3.astype(np.float32)*.28; bl_=cv2.GaussianBlur(m,(0,0),2.2*Q/100); m=np.clip(m+.75*(m-bl_),0,255); bl2=cv2.GaussianBlur(m,(0,0),22*Q/100); m=np.clip(m+.22*(m-bl2),0,255); hs=cv2.cvtColor(m.astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32); hs[...,1]=np.clip(hs[...,1]*1.18,0,255); m=cv2.cvtColor(hs.astype(np.uint8),cv2.COLOR_HSV2BGR); cv2.imwrite(f'/tmp/mh/out/F_{n}.png',np.dstack([m,im[...,3]])); print('OK',n,flush=True)
