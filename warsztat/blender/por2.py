# portrety do rozmów
from h2 import *
import cv2
from lib import srgb
n=sys.argv[1]; Q=int(sys.argv[2]); SPP=int(sys.argv[3])
C=dict(tomasz=(-.42,8),nadia=(-.42,-4),marek=(-.3,3),lena=(-.28,-10),bruno=(-.38,-8),halski=(-.5,-10),wera=(-.46,-6),kania=(-.36,-8))
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=srgb('#26303a'); b.inputs[1].default_value=.26
rz,tw=C[n]; fem=n in('nadia','lena','wera')
def fn(a,P): turn(a,P,'Bip01 Head',(0,0,1),-math.degrees(rz)*.45); turn(a,P,'Bip01 Head',(1,0,0),0 if n!='tomasz' else 3)
h=human2(n,'f_idle_neutral_01' if fem else 'm_idle_neutral_01',0,(0,0,0),rz,fn,2,1); z=h.G['Bip01 Head'].translation.z+.075; hx=wpoint(h,'Bip01 Head')
wm,cl={'tomasz':('#fff0dc','#cfe4ff'),'nadia':('#ffe6c8','#ffc890'),'marek':('#e4ecf4','#9ccfff'),'lena':('#fff0e4','#ff9ac8'),'bruno':('#ffe6c4','#a0f0d8'),'halski':('#fff4e4','#ffd090'),'wera':('#fff0dc','#ffa89a'),'kania':('#ffecd0','#a8d0e8')}[n]; tom=n=='tomasz'; lo=.10 if tom else .78 if n=='kania' else .42
def L(t,loc,to,e,c,sz,ang=0,bl=.5):
    d=bpy.data.lights.new('l',t); d.energy=e; d.color=srgb(c)[:3]
    if t=='SPOT': d.spot_size=math.radians(ang); d.spot_blend=bl; d.shadow_soft_size=sz
    else: d.size=sz
    o=bpy.data.objects.new('l',d); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
L('SPOT',(-1.75,-1.75,z+.95-lo),(hx.x,hx.y,z-.03),{'tomasz':300,'bruno':420,'kania':230,'marek':190,'halski':210,'wera':250}.get(n,190),wm,.05,30); L('AREA',(-.7,-2.6,z-.35),(0,0,z),4.4,'#ffdcb4',.5); L('AREA',(1.25,.75,z+.5),(0,0,z-.1),30 if n=='wera' else 62,cl,.35); L('AREA',(-1.2,1.0,z+.3),(0,0,z-.15),12,'#ffb070',.4)
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; o.location=(hx.x*.6,-3,z); o.rotation_euler=(Vector((hx.x*.6,0,z-(.045 if tom else .085)))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=166 if tom else 164; c.sensor_width=36
r=s.render; r.engine='CYCLES'; s.cycles.samples=SPP; s.cycles.use_denoising=True; r.resolution_x=760; r.resolution_y=950; r.resolution_percentage=Q; r.film_transparent=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.25; r.threads_mode='FIXED'; r.threads=int(os.environ.get('TH','2')); f=f'/tmp/mh/out/R2_{n}.png'; r.filepath=f; bpy.ops.render.render(write_still=True)
im=cv2.imread(f,-1); m=im[...,:3].astype(np.float32); g=m@np.array([.114,.587,.299],np.float32); m=g[...,None]+(m-g[...,None])*(.80 if tom else .88); m=m*(1-(.62*np.clip((np.arange(m.shape[0])/m.shape[0]-.50)/.5,0,1)**1.1))[:,None,None]; m=m+.35*(m-cv2.GaussianBlur(m,(0,0),1.4*Q/100)); cv2.imwrite(f'/tmp/mh/out/P2_{n}.png',np.dstack([np.clip(m,0,255).astype(np.uint8),im[...,3]])); print('OK',n,flush=True)
