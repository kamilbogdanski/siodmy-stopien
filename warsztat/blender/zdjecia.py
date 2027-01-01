# zdjęcia ludzi do zbliżeń: jezioro, sama, razem, uscisk, slub, tv. python zdjecia.py NAZWA procent próbki -> /tmp/mh/foto/NAZWA.png
from iso import *
plat=grid; z_mat=mat; siatka_m=mesh
from h2 import *
import cast2
def swiat(g,d,k):
    # tło: łagodne przejście od dołu do góry
    w=bpy.context.scene.world.node_tree; N=w.nodes; L=w.links; t=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); q=N.new('ShaderNodeValToRGB'); L.new(t.outputs['Generated'],s.inputs[0]); m=N.new('ShaderNodeMapRange'); m.inputs[1].default_value=-.15; m.inputs[2].default_value=.5; L.new(s.outputs[2],m.inputs[0]); L.new(m.outputs[0],q.inputs[0]); q.color_ramp.elements[0].color=srgb(d); q.color_ramp.elements[1].color=srgb(g); L.new(q.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=k
def usmiech(h,k=1.,oczy=.5):
    # unosi kąciki ust i trochę policzki; przód modelu to -Y
    V=np.empty(len(h.o.data.vertices)*3); h.o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); g=h.G
    for b,sx in(('Bip01 LMouthCorner',1),('Bip01 RMouthCorner',-1)):
        p=np.array(g[b].translation); d=np.linalg.norm(V-p,axis=1); w=np.exp(-(d/.016)**2)[:,None]; ax=np.array(g['Bip01 Head'].to_3x3().col[2]); s=np.sign(p[0]-g['Bip01 MUpperLip'].translation.x); V+=w*np.array([s*.0045,.0025,.0075])*k
        c=p+np.array([s*.008,.004,.028]); d=np.linalg.norm(V-c,axis=1); V+=np.exp(-(d/.018)**2)[:,None]*np.array([0,-.003,.003])*k
    h.o.data.vertices.foreach_set('co',V.ravel()); h.o.data.update()
def barwa(h,czesc,k,kolor=(1,1,1),norm=None):
    # k: ile własnego koloru (1 bez zmian), reszta to kolor
    for m in h.o.data.materials:
        if czesc in m.name:
            nt=m.node_tree; b=nt.nodes['Principled BSDF']; l=b.inputs['Base Color'].links
            if l:
                s=l[0].from_socket; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MIX'; x.inputs[0].default_value=1-k; x.inputs[7].default_value=(*kolor,1); nt.links.new(s,x.inputs[6]); nt.links.new(x.outputs[2],b.inputs['Base Color'])
            if norm is not None:
                for n in nt.nodes:
                    if n.type=='NORMAL_MAP': n.inputs[0].default_value=norm
def reka(a,P,str_,cel,lok=(0,0,-1)):
    # prawa/lewa dłoń w punkt cel (układ modelu, metry); łokieć odchylony w stronę lok
    U,F,H=[f'Bip01 {str_} {x}' for x in('UpperArm','Forearm','Hand')]; a.pose(P); u=a.G[U].translation.copy(); l1=(a.G[F].translation-u).length; l2=(a.G[H].translation-a.G[F].translation).length; c=Vector(cel); d=c-u; r=min(d.length,(l1+l2)*.995); d.normalize(); cs=(l1*l1+r*r-l2*l2)/(2*l1*r); p=Vector(lok); p-=d*p.dot(d); p.normalize(); e=u+d*l1*cs+p*l1*math.sqrt(max(0,1-cs*cs)); aim(a,P,U,F,e-u); a.pose(P); aim(a,P,F,H,u+d*r-a.G[F].translation)
def kam(loc,to,lens,res,fs=0): 
    s=bpy.context.scene; d=bpy.data.cameras.new('c'); d.lens=lens; d.clip_end=5000; o=bpy.data.objects.new('c',d); s.collection.objects.link(o); s.camera=o; o.location=loc; look(o,to); s.render.resolution_x,s.render.resolution_y=res
    if fs: d.dof.use_dof=True; d.dof.aperture_fstop=fs; d.dof.focus_distance=(Vector(to)-Vector(loc)).length
def lampa(loc,to,e,c,s): return al(loc,to,e,c,s,exp=0)
G=lambda d:(lambda a,P:turn(a,P,'Bip01 Head',(0,0,1),d))
def wlosy(h,kolor=(.035,.02,.012),ile=1.):
    # siwe (mało nasycone) miejsca tekstury głowy i włosów zmienia na ciemne
    for m in h.o.data.materials:
        if 'body' in m.name or 'glasses' in m.name: continue
        nt=m.node_tree; b=nt.nodes['Principled BSDF']; l=b.inputs['Base Color'].links
        if not l: continue
        s=l[0].from_socket; q=nt.nodes.new('ShaderNodeSeparateColor'); q.mode='HSV'; nt.links.new(s,q.inputs[0]); r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.20 if 'head' in m.name else .55; r.inputs[2].default_value=.34 if 'head' in m.name else .9; r.inputs[3].default_value=ile; r.inputs[4].default_value=0; nt.links.new(q.outputs[1],r.inputs[0]); x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[7].default_value=(*kolor,1); nt.links.new(r.outputs[0],x.inputs[0]); nt.links.new(s,x.inputs[6]); nt.links.new(x.outputs[2],b.inputs['Base Color'])
def mloda(h): wlosy(h); barwa(h,'head',.85,(.62,.42,.33),.25)
def jezioro():
    swiat('#9fb4c4','#e6dcc8',1.1); random.seed(3); box(3000,2400,1,(0,1290,-3),mat('#4a5a62',.12,bump=.5,scale=.09,stretch=(.3,1,1)),bev=0); box(400,130,2,(0,25,-1),mat('#8a7a5a',.9,bump=.6,scale=.4,var=.4),bev=0)
    for x,w,h in((-420,520,70),(60,600,46),(480,480,88)): ball(1,(x,1500,-4),mat('#3a4a4a',.95),(w,90,h))
    for i in range(70): x=R(-900,900); cyl(R(9,14),R(40,70),(x,1380+R(-20,20),18),mat('#27332e',.95),r2=.1,n=7)
    [box(2.2,52,.8,(26+i*2.5,112,1.4),mat('#6a5a48',.8,bump=.3),bev=.1) for i in range(5)]; [cyl(.8,9,(25+q*13,90+k*18,-.5),mat('#4a3c2e',.8),n=10) for q in(0,1) for k in range(4)]
    a=human2('marek','m_idle_neutral_01',20,(3.4,1.6,0),.18,lambda a,P:(G(-14)(a,P),reka(a,P,'R',(-.48,.16,1.16),(0,.5,-1))),2); b=human2('nadia','f_idle_neutral_01',20,(-2.6,0,0),.14,G(8),2); usmiech(a,1); usmiech(b,1.1); mloda(b)
    lampa((-90,-120,120),(0,0,12),420000,'#fff0d8',16); lampa((60,-60,30),(0,0,12),20000,'#cfe0ff',30); kam((-4,-62,15.5),(1.2,0,13.2),96,(1180,880),2)
def pokoj(c='#8a8272'): box(120,1,60,(0,14,20),mat(c,.9,bump=.1,var=.15),bev=0); box(120,60,1,(0,0,-.5),mat('#3a2c20',.5),bev=0); box(120,.6,2,(0,13.2,10),mat('#5a4a38',.5),bev=.1)
def sama():
    pokoj(); world(.5,'#b8b4aa'); box(11,.6,13,(9,13,17),emat('#f0ecdf',1.6),bev=0); [box(.6,1,13.6,(x,12.6,17),mat('#d8d0c0',.5)) for x in(3.4,9,14.6)]; box(13,2,.7,(9,12.2,10.2),mat('#d8d0c0',.5))
    b=human2('nadia','f_idle_neutral_01',120,(-.6,2,0),.5,lambda a,P:(G(24)(a,P),turn(a,P,'Bip01 Head',(1,0,0),7)),2); wlosy(b,ile=.55); barwa(b,'head',.92,(.6,.42,.33),.6); lampa((30,-20,30),(0,2,14),16000,'#ffffff',6); kam((0,-40,15),(2,2,14.2),88,(880,1100),2)
def razem():
    pokoj('#6a6458'); world(.45,'#b8b4aa'); box(9,.6,11,(-9,13,19),mat('#3a2c20',.4),bev=.2); box(7.6,.7,9.6,(-9,12.8,19),mat('#9a9484',.8),bev=0)
    a=human2('marek','m_idle_neutral_01',20,(3,2.6,0),-.12,G(0),2); b=human2('nadia','f_idle_neutral_01',20,(-2.8,1,0),.1,G(-16),2); usmiech(a,1); usmiech(b,.45); barwa(b,'head',1,norm=1.5); lampa((-26,-34,30),(0,2,14),26000,'#ffffff',5); kam((.4,-46,15),(.4,2,13.6),80,(1180,880),2)
def komendant():
    s=cast2.Av('Security_Male_01').drop(lambda m,c:'equipment' in m or 'head' in m); h=cast2.Av('Male_Adult_08'); return s.graft(h,'head')
def dlon(a,P,rz,kier):
    # dłoń w stronę kier (układ świata, postać obrócona o rz)
    a.pose(P); aim(a,P,'Bip01 R Hand','Bip01 R Finger2',Matrix.Rotation(-rz,3,'Z')@Vector(kier))
def uscisk():
    global cast; import h2; c0=h2.cast; h2.cast=lambda n:komendant() if n=='komendant' else c0(n)
    world(.5,'#a8b0b8'); box(160,1,70,(0,24,25),mat('#6a7076',.85,bump=.1),bev=0); box(160,70,1,(0,0,-.5),mat('#5a5a58',.5),bev=0)
    for x in(-17,13.5): cyl(.3,46,(x,20,12),BRASS(),n=12); plat(9,26,mat('#a02028' if x<0 else '#d8d4c8',.9),lambda a,b,u,v:(a*(.6+.4*v),b,1.2*sin(a*1.6)*(.5+.5*(1-v))),40,10,(x+2.5,19,21),(pi/2,0,0))
    def car(x): box(40,15,8,(x,20,6),mat('#e4e6e8',.15,coat=1),bev=2.4)
    d=7.6; P=(0,-3.6,10.4)
    L=human2('halski','m_idle_neutral_01',20,(-3.5,0,0),.95,lambda a,Q:(reka(a,Q,'R',tuple(Matrix.Rotation(-.95,3,'Z')@((Vector(P)+Vector((-.75,.12,0))-Vector((-3.5,0,0)))/10)),(-.6,0,-1)),dlon(a,Q,.95,(1,0,.05)),G(-34)(a,Q)),2)
    K=human2('komendant','m_idle_neutral_01',90,(3.5,0,0),-.95,lambda a,Q:(reka(a,Q,'R',tuple(Matrix.Rotation(.95,3,'Z')@((Vector(P)+Vector((.75,-.12,0))-Vector((3.5,0,0)))/10)),(-.6,0,-1)),dlon(a,Q,-.95,(-1,0,.05)),G(34)(a,Q)),2)
    usmiech(L,1.2); usmiech(K,.8); lampa((-30,-60,40),(0,0,12),60000,'#ffffff',5); lampa((40,-30,30),(0,0,12),12000,'#ffffff',10); kam((0,-54,14),(0,0,13),92,(1240,900),2.8)
def slub():
    global K; import h2; c0=h2.cast
    def W(n):
        if n!='panna': return c0(n)
        s=cast2.Av('Business_Female_03'); h=cast2.Av('Female_Adult_07'); s.drop(lambda m,c:'head' in m or 'opacity' in m); s.graft(h,'head'); s.graft(h,'opacity'); return s
    h2.cast=W; world(.55,'#c8c0b0'); box(200,1,90,(0,40,30),mat('#8a8070',.9,bump=.1),bev=0); box(200,90,1,(0,0,-.5),mat('#6a6258',.5),bev=0)
    for x in(-22,22): cyl(3,80,(x,30,30),mat('#b0a898',.7,bump=.1),n=40); [ball(R(1,1.9),(x+R(-4.5,4.5),22+R(-2,2),11+R(-3,4)),mat(random.choice(['#f4f0e8','#e8dcd0','#4a5a40']),.7,sss=.1)) for _ in range(46)]; lathe([(2,0),(1.2,2),(1.8,8),(3.6,9)],mat('#d0c8b8',.5),(x,22,0))
    a=human2('halski','m_idle_neutral_01',20,(-2.9,1,0),.16,G(6),2); b=human2('panna','f_idle_neutral_01',20,(2.6,-.3,0),-.1,lambda a,P:(reka(a,P,'R',(-.05,-.27,1.0),(-1,.2,-.6)),reka(a,P,'L',(.05,-.25,1.03),(1,.2,-.6)),G(38)(a,P),turn(a,P,'Bip01 Head',(1,0,0),5)),2); usmiech(a,1.5); barwa(b,'body',.12,(.86,.83,.78)); barwa(a,'body',.35,(.03,.03,.035)); barwa(a,'head',.85,(.62,.42,.33),.4)
    hd=wpoint(b,'Bip01 Head'); v=mat('#ffffff',.9,alpha=.34); plat(1,1,v,lambda x,y,u,t:((1.25+2.2*t)*sin((u-.5)*3.6),(.9+1.9*t)*cos((u-.5)*3.6)+.15*sin(u*40)*t,2.05-t*11),60,40,(hd.x,hd.y+.1,hd.z)); [ball(.24,(hd.x+1.05*sin(q),hd.y+.35-.9*cos(q)*.7,hd.z+1.85),mat('#f4f0e8',.5)) for q in np.linspace(-1.5,1.5,11)]
    for _ in range(330):
        v=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized(); v=Vector((v.x*1.15,v.y*.9,abs(v.z)*1.05-.25)); z=random.random()<.22; ball(R(.1,.24),(2.6+v.x,-3.5+v.y,10.9+v.z),mat('#55653f' if z else random.choice(['#f6f2ea','#f0dcd8','#efe6d0']),.6,sss=.1),n=12)
    lathe([(.25,-2.2),(.3,-1),(.9,.2)],mat('#f4f0e8',.5),(2.6,-3.5,10.9))
    lampa((-30,-50,40),(0,0,14),42000,'#ffffff',5); lampa((30,-20,24),(0,0,14),9000,'#ffffff',8); kam((0,-50,15.6),(0,0,14.1),104,(1180,900),2.4)
def tv():
    world(.35,'#8aa0b8'); box(200,1,80,(0,30,30),mat('#1d5a68',.6),bev=0); ad=imat('n_pam',emit=2.2,alpha=True); plat(40,9.1,ad,nx=1,ny=1,loc=(0,29,23.5),rot=(pi/2,0,0)); box(200,90,1,(0,0,-.5),mat('#3a3a40',.3),bev=0)
    a=human2('halski','m_idle_neutral_01',40,(0,0,0),-.15,lambda a,P:(reka(a,P,'R',(-.06,-.34,1.16),(-1,.2,-.6)),reka(a,P,'L',(.05,-.30,1.19),(1,.2,-.6)),G(8)(a,P)),2); usmiech(a,1.6); [human2(n,'f_idle_neutral_01' if n=='nadia' else 'm_idle_neutral_01',60,(x,12,0),z,None,1) for n,x,z in(('bruno',-13,.3),('marek',13,-.3))] if 0 else None
    plat(70,1.6,mat('#d01a28',.4,sheen=.5),lambda x,y,u,v:(x,y-.0009*x*x*0+.25*sin(x*.3),.3*sin(x*.8)),120,4,(0,-5.4,9),(pi/2,0,0)); [cyl(.16,1.5,(x,-4.4+.3,13.2+y),emat('#d8d8d8',.3)) for x,y in()]
    [(cyl(.2,13,(x,-12,2),STEEL(),n=10),cyl(.5,1.6,(x,-11.4,9.2),mat('#101214',.5),(1.0,0,0),n=16)) for x in(-3.2,0,3.4)]
    lampa((-24,-50,40),(0,0,13),46000,'#ffffff',5); lampa((34,-10,30),(0,0,14),15000,'#9ad8ff',6); kam((0,-46,14.5),(0,0,14.4),70,(1100,820),3)
if __name__=='__main__':
    n,q,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); reset(); random.seed(5); globals()[n](); print({m.name for m in bpy.data.materials if 'head' in m.name or 'opac' in m.name}); s=bpy.context.scene; r=s.render; r.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.cycles.transparent_max_bounces=24; r.threads_mode='FIXED'; r.threads=int(os.environ.get('TH','2')); r.resolution_percentage=q; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=float(os.environ.get('EV','0')); r.filepath=f'/tmp/mh/foto/{n}.png'; bpy.ops.render.render(write_still=True); print('OK',n,flush=True)
