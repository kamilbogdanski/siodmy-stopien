import sys,time; sys.path.insert(0,'/tmp/mh')
from cast import *
import cv2
def area(loc,to,e,c,s):
    d=bpy.data.lights.new('a','AREA'); d.energy=e; d.color=srgb(c)[:3]; d.size=s; o=bpy.data.objects.new('a',d); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
C=dict(tomasz=('#ffe0b8','#19d8d0','#ff4a7a',-.42,(-1,-10,2)),nadia=('#ffd8a8','#ff9a40','#5a8aff',-.42,(8,-8,4)),marek=('#8ea6c4','#2ab0ff','#2ab0ff',-.3,(2,-6,0)),lena=('#ffe0d0','#ff3a98','#19d8d0',-.28,(2,-10,-4)),bruno=('#ffd8a0','#19e0a8','#ff4a4a',-.38,(6,-10,3)),halski=('#fff0d8','#ffb040','#2ac8ff',-.5,(-4,-18,-2)))
TW=os.environ.get("TW");Q=int(sys.argv[2]); SPP=int(sys.argv[3])
for n in sys.argv[1].split(','):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=srgb('#1a3a48'); b.inputs[1].default_value=.55
    k,r1,r2,rot,hp=C[n]; h=cast(n); P={'head':hp,'neck01':(2,0,0)}
    h.build(P,rot=rot); z=h.joint('head').z; hd=h.joint('head')
    noir=1; tom=n=='tomasz'; wm,cl={'tomasz':('#fff0dc','#cfe4ff'),'nadia':('#ffe6c8','#ffc890'),'marek':('#e4ecf4','#9ccfff'),'lena':('#fff0e4','#ff9ac8'),'bruno':('#ffe6c4','#a0f0d8'),'halski':('#fff4e4','#ffd090')}[n]; lo=0 if tom else .42
    if noir:
        b.inputs[0].default_value=srgb('#26303a'); b.inputs[1].default_value=.22; hd=h.joint('head')
        def spot(loc,to,e,c,ang,s,bl=.25): d=bpy.data.lights.new('s','SPOT'); d.energy=e; d.color=srgb(c)[:3]; d.spot_size=math.radians(ang); d.spot_blend=bl; d.shadow_soft_size=s; o=bpy.data.objects.new('s',d); s_.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
        s_=s; spot((-1.75,-1.75,z+1.0-lo),(0,0,z+.02),420 if tom else {'bruno':430,'marek':165,'halski':190}.get(n,205),wm,26,.03,.5); area((-.7,-2.6,z-.35),(0,0,z+.05),3.2,'#ffdcb4',.5); area((1.25,.75,z+.55),(0,0,z-.05),70,cl,.35); area((-1.2,1.0,z+.3),(0,0,z-.1),12,'#ffb070',.4)
    else:
        area((-1.3,-1.5,z+.55),(0,0,z+.02),44,k,.5); area((-.2,-2.2,z-.4),(0,0,z-.1),9,k,1); area((1.1,.7,z+.35),(0,0,z),95,r1,.5); area((-1.1,.9,z+.2),(0,0,z-.1),60,r2,.5)
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; big=n=='bruno';  o.location=(0,-3,z-.02); o.rotation_euler=(Vector((0,0,z-(.06 if tom else .1)))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=126 if big else 162 if tom else 146; c.sensor_width=36
    s.render.engine='CYCLES'; s.cycles.samples=SPP; s.cycles.use_denoising=True; s.render.resolution_x=760; s.render.resolution_y=950; s.render.resolution_percentage=Q; s.render.film_transparent=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.25; s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('TH','2')); f=f'/tmp/mh/out/R_{n}.png'; s.render.filepath=f; bpy.ops.render.render(write_still=True)
    if noir:
        im=cv2.imread(f,cv2.IMREAD_UNCHANGED); m=im[...,:3].astype(np.float32); g=m@np.array([.114,.587,.299],np.float32); m=g[...,None]+(m-g[...,None])*(.72 if tom else .85); m=m*(1-(.62*np.clip((np.arange(m.shape[0])/m.shape[0]-.50)/.5,0,1)**1.1))[:,None,None]; m=m+.35*(m-cv2.GaussianBlur(m,(0,0),1.4*Q/100)); cv2.imwrite(f'/tmp/mh/out/P_{n}.png',np.dstack([np.clip(m,0,255).astype(np.uint8),im[...,3]])); print('OK',n,flush=True); continue
    im=cv2.imread(f,cv2.IMREAD_UNCHANGED); a=im[...,3:].astype(np.float32)/255; c3=im[...,:3]; k5=cv2.edgePreservingFilter(c3,flags=1,sigma_s=14*Q/100,sigma_r=.16).astype(np.float32); m=k5*.72+c3.astype(np.float32)*.28; bl_=cv2.GaussianBlur(m,(0,0),2.2*Q/100); m=np.clip(m+.75*(m-bl_),0,255); bl2=cv2.GaussianBlur(m,(0,0),22*Q/100); m=np.clip(m+.22*(m-bl2),0,255); hs=cv2.cvtColor(m.astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32); hs[...,1]=np.clip(hs[...,1]*1.18,0,255); m=cv2.cvtColor(hs.astype(np.uint8),cv2.COLOR_HSV2BGR); cv2.imwrite(f'/tmp/mh/out/P_{n}.png',np.dstack([m,im[...,3]])); print('OK',n,flush=True)
