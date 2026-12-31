import numpy as np
import sys; sys.path.insert(0,'/tmp/mh')
exec(open('/tmp/mh/lib.py').read())
S={}
def sc(f): S[f.__name__]=f; return f
def page(t,w,h,x=0,y=0,z=.06,r=0,c=.35,k=0): return grid(w,h,imat('n_'+t,r=.75,bump=.06),lambda a,b,u,v:(a,b,c*(.5+.5*fb(a*.12+k,b*.12+3))+.5*c*max(0,abs(a)/w*2-.7)),60,60,(x,y,z),(0,0,r))
def lights(k=1,warm='#ffc07a',cool='#17c8c0',mag='#ff3a88',at=(0,0,0)):
    area((-9+at[0],7+at[1],13),at,2100*k,warm,3); area((12+at[0],3+at[1],7),at,1500*k,cool,3); area((-4+at[0],14,5),at,700*k,mag,4)
desk=lambda:table('#4a2a18','#1c0e08')
BR=lambda:mat('#a8843a',.22,1,rvar=.12); bl=lambda:mat('#0b0c0e',.25,.2,coat=.6)
def pencil(x,y,r,c='#a8781c'): e=bpy.data.objects.new('p',None); bpy.context.collection.objects.link(e); e.location=(x,y,.35); e.rotation_euler=(0,0,r); cyl(.32,11,(0,0,0),mat(c,.35,coat=.4),(0,pi/2,0),n=6,par=e); cyl(.32,1.4,(6.1,0,0),mat('#c8a070',.7),(0,pi/2,0),n=16,r2=.03,par=e)
D3=lambda t=(0,0,0),lens=62,h=15,b=-13,f=5: cam((1.2+t[0],b+t[1],h+t[2]),t,lens,f,(900,900),exp=.1)
@sc
def akta(): desk(); box(15,20,.25,(.6,-.3,.13),mat('#a8804a',.8,bump=.1),(0,0,.06),bev=.05); page('akta',12.4,17,0,0,.32,.02); tube([(-4,8.6,.7),(-4,6.6,.7),(-3.4,6.4,.7),(-3.4,8.9,.7),(-4.5,8.9,.7),(-4.5,6,.7)],.09,STEEL()); pencil(8.6,-3,1.3); lights(); D3((0,-.6,0),56,17)
@sc
def foto():
    desk(); box(13,10,.12,(0,0,.1),mat('#e8e2d2',.5),(0,0,-.08),bev=.03); decal('n_fot',11.8,8.8,(0,0,.18),(0,0,-.08),r=1,coat=0); box(9,7,.1,(5,4.4,.05),mat('#d8d2c0',.5),(0,0,.4),bev=.03); lathe([(3,0),(3.2,.6),(3,1.2),(2.8,1.2),(2.9,.6)],bl(),(1.0,-4.6,.4)); cyl(2.9,.3,(1.0,-4.6,1.1),mat('#e8ffff',.02,trans=1,ior=1.4),n=64); cyl(.45,5,(-2.8,-7.2,.8),bl(),(0,pi/2,.6)); lights(); D3((0,0,0),62)
@sc
def szuflada():
    w=WOOD('#4a2814','#1c0e06'); box(20,16,.5,(0,1,-.2),w); [box(.6,16,4,(q*10,1,2),w) for q in(-1,1)]; box(20.6,.6,4.6,(0,-7,2.1),w); box(20.6,.6,4,(0,9,2),w); page('quit',8,10.3,-1.6,1,.3,.18); lathe([(0,.2),(.9,0),(.95,2.6),(.8,2.6),(.75,.4)],mat('#a8c8c0',.05,trans=.9),(6,4,.1)); pencil(5.4,-1.4,.5); [cyl(.5,.08,(4+i*1.1,-4+.6*(i%2),.2),BR(),n=24) for i in range(3)]; lights(1.1); D3((0,.4,1),56,17)
@sc
def sekretarka():
    desk(); box(12,8.4,2.4,(0,0,1.2),mat('#1c1e20',.35,.2),bev=.35); box(5.6,3.6,.2,(-2.2,1,2.45),mat('#0a1416',.05,coat=1),bev=.1); [cyl(.75,.3,(-3.6+i*2.7,1,2.5),mat('#d8d0c0',.4),n=24) for i in range(2)]; [box(1.3,.9,.4,(-4.4+i*1.7,-2.6,2.5),mat('#3a3e42',.4),bev=.12) for i in range(4)]; box(1.4,.9,.4,(4.2,-2.6,2.5),emat('#ff2a2a',9),bev=.12); decal('n_sekr',5,1.67,(3.2,2.1,2.44),(0,0,.04),r=.8); tube([(-6,2,1),(-9,3,.3),(-10,6,.2),(-7,10,.2)],.2,bl()); lathe([(0,.2),(1.5,0),(1.7,2.2),(1.5,2.2),(1.4,.5)],mat('#d8d0c0',.2,coat=1),(8.6,2,0)); lights(); D3((0,0,1),60)
@sc
def automat():
    m=mat('#5a1a1e',.35,.4,coat=.5,bump=.1); box(30,1,30,(0,1,6),m); box(11,2,16,(-3,-.6,8),mat('#2a3034',.3,.7),bev=.4); [box(1.3,.5,1.2,(-4.6+i*1.7,-1.8,9.6-j*1.6),STEEL(),bev=.15) for i in range(3) for j in range(4)]; tube([(-7,-2,14),(-8.4,-2.6,13.4),(-8.6,-2.8,8),(-7.2,-2.2,7)],.9,bl(),res=2); tube([(-7.8,-2.4,6.6),(-7,-2.6,2),(-2,-2.4,0),(2,-1,3)],.25,STEEL()); box(5,.3,2,(-2.8,-1.75,13),emat('#4affc0',1.4),bev=.1); e=page('bilon',7,11,0,0,0,0,.5); e.rotation_euler=(pi/2,0,.05); e.location=(6.6,-.6,6.6); box(3,.4,.5,(6.6,-.5,12.2),STEEL(),bev=.1); area((-4,-10,20),(0,0,8),2300,'#ffdc90',3); area((14,-8,6),(3,0,7),1700,'#17c8c0',3); area((0,-14,2),(0,0,6),500,'#ff3a88',4); cam((3.5,-22,9),(1.6,0,7.4),58,5,(900,900),exp=.1)
@sc
def domofon():
    box(40,1,40,(0,1,0),mat('#5a3a30',.75,bump=.5,scale=2,var=.4)); box(12,1.4,17,(0,-.2,0),STEEL(),bev=.5); box(8.6,.4,7.8,(0,-1,3),bl(),bev=.2); decal('n_wejscia',7.8,6.9,(0,-1.25,3),(pi/2,0,0),emit=2.6,r=.1); [cyl(.7,.5,(-3+i*2,-1.1,-3.4-j*2),mat('#c8ccd0',.25,.9),(pi/2,0,0),n=32,bev=.1) for i in range(4) for j in range(2)]; drops(260,lambda:(random.uniform(-6,6),-.92,random.uniform(-8,8))); area((-8,-10,12),(0,0,2),1700,'#ffb45a',3); area((11,-9,2),(0,0,0),1500,'#17c8c0',3); area((0,-8,-12),(0,0,-4),600,'#ff3a88',3); cam((3,-20,1),(0,0,.4),52,5,(900,900),exp=.1)
@sc
def rachunek(): desk(); box(14,19,.7,(.3,-.2,.35),mat('#3a1418',.6,bump=.2),(0,0,-.08),bev=.12); page('zeszyt',12.8,17.6,0,0,.75,-.08); lathe([(0,.3),(1.8,0),(2.2,4.4),(2,4.4),(1.7,.6)],mat('#c8e8e0',.03,trans=.95),(8.4,5.4,0)); pencil(7,-5,1.1,'#7a1c20'); lights(1,'#ffb060','#17e0b0'); D3((0,0,.4),58,17)
@sc
def tasma():
    desk(); box(11,7,1.1,(0,0,.55),mat('#15171a',.3,coat=.3),(0,0,.12),bev=.18); decal('n_kaset',9.6,3.8,(-.1,1,1.13),(0,0,.12),r=.7); box(5,1.6,.1,(.2,-1.7,1.12),mat('#c8d8d8',.05,trans=.7),(0,0,.12),bev=.05); [cyl(.62,.2,(.2+q*1.6,-1.7+q*.2,1.14),mat('#e8e4d8',.5),n=24) for q in(-1,1)]; grid(14,9,mat('#b8904a',.8,bump=.1),lambda a,b,u,v:(a,b,.15*fb(a*.2,b*.2)),30,30,(-5,5,.1),(0,0,.5)); tube([(3,-3.6,.2),(5,-5,.15),(8,-4,.15),(9,-6.4,.15),(6,-7.6,.15)],.07,mat('#3a2014',.2)); lights(); D3((0,0,.4),66)
@sc
def bezpiecznik():
    box(40,1,40,(0,2,0),mat('#3a4a46',.8,bump=.4,scale=2,var=.4)); box(14,1.2,18,(0,1,0),mat('#8a7a20',.45,.4,bump=.25,scale=6,var=.4),bev=.3); box(12,.4,16,(0,.3,0),mat('#23282a',.4,.5),bev=.1); [cyl(.95,1.6,(-3.8+i*2.5,-.4,-4.6),mat('#d8d0bc',.2,coat=1),(pi/2,0,0),n=32,bev=.2) for i in range(4)]; decal('n_bez',5,2,(0,.05,6.2),(pi/2,0,0),r=.6); cyl(2.2,.6,(0,-.1,1.4),STEEL(),(pi/2,0,0),n=48); box(1.1,1.4,5.6,(1.6,-.9,-.2),mat('#a01c20',.25,coat=.8),(0,-.75,0),bev=.4); [box(.12,.04,random.uniform(.8,1.8),(random.uniform(-1,3),-1.62+.0*i,random.uniform(-1.4,1.4)),mat('#c8b8a0',.9),(0,random.uniform(-.8,.8),0),bev=0) for i in range(0)]; [tube([(-5+i*3.2,.2,8),(-5+i*3.2+random.uniform(-1,1),-.3,5),(-3.8+i*2.5,0,-3)],.18,mat(c,.4)) for i,c in enumerate(('#a02020','#1c4a8a','#c8a020','#101010'))]; area((-9,-9,9),(0,0,0),1500,'#ffb45a',3); area((11,-8,3),(0,0,0),1700,'#20e0b0',3); cam((4,-19,2),(0,0,.4),52,5,(900,900),exp=.1)
@sc
def porecz():
    box(60,1,40,(0,9,0),mat('#33443f',.8,bump=.3,scale=2,var=.4)); w=mat('#6a2f1a',.2,0,bump=.25,scale=5,coat=.8,var=.3); tube([(-20,0,7),(20,0,-4)],1.5,w); [tube([(x,0,3-.275*x-1.5),(x,0,-18)],.35,STEEL()) for x in range(-18,19,6)]; rr=[(-2.6+i*.95,-1.42,2.4-.275*(-2.6+i*.95)) for i in range(5)]; [tube([(x,y,z+.9),(x+.25,y-.02,z),(x+.2,y+.12,z-1)],.13,mat('#c89a6a',.9)) for x,y,z in rr]; [ball(random.uniform(.12,.34),(1+random.uniform(-2.4,3.4),-1.46,1.4+random.uniform(-.7,.5)),mat('#4a0608',.12,coat=1),(1,.12,1)) for _ in range(16)]; area((-8,-10,14),(0,0,2),1700,'#eaf4ff',1.4); area((12,-6,-4),(0,0,0),1600,'#17c8c0',3); area((-14,2,8),(0,0,2),900,'#ff3a50',3); cam((3,-19,6),(.4,0,1.6),62,4,(900,900),exp=.1)
@sc
def spinka():
    T=mat('#46534e',.5,bump=.5,scale=3,var=.4,kind='noise'); box(40,16,3,(0,-6,-1.5),T,bev=.3); box(40,16,8,(0,10,0),T,bev=.3); m=BR(); cyl(2.1,.5,(0,-.6,1.6),m,(.9,.25,0),bev=.12,n=64); cyl(1.75,.1,(-.06,-.8,1.82),mat('#0a4a56',.1,.2,coat=1),(.9,.25,0),n=64); [tube([(-.06+r*cos(a)*.95,-.86+r*sin(a)*.62,1.86+r*sin(a)*.72) for a in [i*pi/16 for i in range(33)]],.07,m) for r in(.6,1.2)]; cyl(.3,2,(.2,.2,.9),m,(.9,.25,0),n=24); [grid(.6,.4,mat('#7a7a6a',.95),lambda a,b,u,v:(a,b,.1*fb(a*4,b*4)),6,6,(random.uniform(-8,8),random.uniform(-7,1),.05),(0,0,random.uniform(0,6))) for _ in range(40)]; torch((-3,-12,12),(0,-.5,1),4200,34); area((10,-2,5),(0,0,1),700,'#17c8c0',2); area((-9,4,6),(0,0,1),500,'#ff3a50',2); cam((1.6,-10,6.4),(0,-.4,1.3),70,3.2,(900,900),exp=.1)
@sc
def kroki():
    T=mat('#4a5a54',.45,bump=.4,scale=2,var=.4,coat=.3); [box(40,6,3,(0,i*5,i*2.6-1.5),T,bev=.2) for i in range(-1,6)]; import math as M_
    def shoe(x,i,c,rot=0): imf=mat(c,.9); e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e); e.location=(x,i*5-.6,i*2.6+.03); e.rotation_euler=(0,0,rot); cyl(.95,.04,(0,1.1,0),imf,n=32,par=e).scale=(1,1.7,1); cyl(.75,.04,(0,-1.4,0),imf,n=24,par=e)
    for i in range(0,5): shoe(-5+(i%2)*2.2,i,'#17c8c0'); shoe(-.4+(i%2)*2.2,i,'#ffb45a')
    for i in range(0,5): shoe(5+(i%2)*2.2,i,'#ffb45a',pi)
    torch((0,-14,26),(0,8,4),16000,40); area((16,0,16),(0,6,4),1500,'#17c8c0',4); area((-16,6,14),(0,6,4),900,'#ff3a88',4); cam((0,-17,21),(1,7,3.4),46,6,(900,900),exp=.1)
@sc
def umowa(): desk(); page('umowa',12.4,17,0,0,.1,-.05); page('umowa',12.4,17,1.2,.7,.01,.1,c=.02); lathe([(0,.3),(1.5,0),(1.8,2),(1.6,2),(1.3,.5)],mat('#e8dcc8',.15,coat=1),(8.2,4.6,0)); tube([(5,-6,.5),(9.6,-2.6,.5)],.34,bl()); lights(1,'#ffb868'); D3((0,-.6,0),56,17)
@sc
def kapelusz():
    desk(); f=mat('#4a4038',.95,bump=.3,scale=30,sheen=.7); K=(1.18,1,1)
    def hat(x,y,u,t,): return (x,y,0)
    n=72; V=[];F=[]; prof=[(9.4,.9),(8.6,.35),(7,.15),(5.5,.3),(5.05,.8),(4.95,3),(4.75,5),(4.3,6.2),(3.2,6.7),(1.6,6.6),(.01,6.5)]
    for r,z in prof:
        for k in range(n):
            a=2*pi*k/n; x,y=r*cos(a),r*sin(a)*1.16; zz=z
            if r>5.2: zz+=.9*abs(cos(a))**2*(r-5.2)/4.2-.35*max(0,-sin(a))*(r-5.2)/4.2
            if z>4: q=(z-4)/2.7; x*=1-.28*q*max(0,-sin(a)*.9+.1); zz-=1.5*q*math.exp(-(x/1.1)**2)*(r<4.5)
            V.append((x,y,zz))
    for i_ in range(len(prof)-1):
        for k in range(n): F.append((i_*n+k,i_*n+(k+1)%n,(i_+1)*n+(k+1)%n,(i_+1)*n+k))
    o=mesh(V,F,f); o.rotation_euler=(0,0,.45); d=o.modifiers.new('s','SUBSURF'); d.levels=1; d.render_levels=2; t=o.modifiers.new('t','SOLIDIFY'); t.thickness=.16
    b=lathe([(5.12,.75),(5.2,.8),(5.14,2.3),(5.0,2.35)],mat('#15110f',.35,sheen=.5),(0,0,0),sc=(1,1.16,1)); b.rotation_euler=(0,0,.45)
    d=decal('n_kapel',4.6,1.95,(.4,-7.6,2.1),(0,0,0),r=.7); d.rotation_euler=(1.0,0,-.12); lights(1.35); area((0,-14,9),(0,-4,2),500,'#fff0d8',2); cam((2.4,-19,15),(0,-1.2,2.6),40,7,(900,900),exp=.1)
@sc
def karta(): desk(); box(11,6.9,.14,(0,0,.3),mat('#e8f0f0',.2,coat=1),(.04,0,.14),bev=.05); decal('n_kartaL',10.6,6.5,(0,0,.4),(.04,0,.14),r=.55,emit=.12); tube([(-5.4,2.6,.4),(-9,6,.2),(-4,10,.2),(3,9,.2),(6,6,.2),(9,8,.2)],.22,mat('#c8206a',.6)); lights(1.1); D3((0,.4,0),62)
@sc
def zgloszenie(): 
    box(60,60,1,(0,0,-.5),mat('#7f979c',.3,.3,bump=.05)); box(14,19.6,.4,(0,.2,.2),mat('#1c2a30',.3,.4),bev=.2); page('zglosz',12.4,17,0,-.4,.44,.03); box(5,1.6,.7,(0,8.6,.7),STEEL(),bev=.2); lights(1,'#d8f4ff','#17c8e8','#ff3a98'); D3((0,-.6,0),56,17)
@sc
def echo():
    box(60,1,40,(0,3,0),mat('#26343a',.3,.7,bump=.05)); box(15,.6,9,(0,2.2,0),STEEL(),bev=.3); decal('n_echo4',13.4,7.45,(0,1.85,0),(pi/2,0,0),emit=1.6,r=.1); [cyl(.35,.3,(a*6.9,1.9,b*3.9),STEEL(),(pi/2,0,0),n=6) for a in(-1,1) for b in(-1,1)]; tube([(-14,1.4,-7),(14,1.4,-7)],.35,emat('#ff3a98',14)); drops(120,lambda:(random.uniform(-7,7),1.8,random.uniform(-4,4)),.01,.03); area((-8,-10,8),(0,2,0),1300,'#17c8e8',3); area((8,-8,-6),(0,2,0),900,'#ff3a98',3); cam((5,-16,2),(0,2,-.6),52,4,(900,900),exp=.1)
@sc
def raport(): desk(); page('raport',12.4,17,0,0,.12,.06); [page('raport',12.4,17,.5*i,.3*i,.02,.06+.05*i,c=.02) for i in(1,2)]; box(2.6,1.2,.4,(-3.6,7.6,.5),STEEL(),bev=.1); [cyl(.5,.1,(6+i,-7+i*.8,.1),STEEL(),n=20) for i in range(2)]; lights(1,'#ffb868'); D3((0,-.6,0),56,17)
@sc
def fotografia():
    box(50,1,40,(0,2,0),mat('#26343a',.5,bump=.1)); box(15,1,12,(0,1,0),BR(),bev=.3); box(13.4,.3,10.4,(0,.45,0),mat('#12181a',.7)); decal('n_por',12.4,9.4,(0,.28,0),(pi/2,0,0),r=.12,coat=1); tube([(3.62+1.15*cos(a),.1,0.64+1.15*sin(a)) for a in [i*pi/24 for i in range(49)]],.09,mat('#e02030',.5,emit=.5)); area((-9,-10,9),(0,1,0),1500,'#ffb45a',3); area((11,-9,0),(0,1,0),900,'#17c8e8',3); cam((2.5,-17,1),(0,1,0),52,4,(900,900),exp=.1)
@sc
def liscik(): desk(); decal('n_liscik',15,11.25,(-.4,0,.16),(0,0,.09),r=.8); box(15,11.25,.1,(-.4,0,.09),mat('#cdb88e',.85),(0,0,.09),bev=.02); lathe([(0,.1),(2.1,0),(.35,.5),(.3,5),(2.5,6.4),(2.7,9)],mat('#e8f0f0',.03,trans=1,ior=1.45),(8.2,5.2,0)); lights(1,'#ffb868'); D3((0,0,0),58)
@sc
def udzialy(): desk(); page('udzialy',12.4,17,0,0,.12,-.05); box(14.6,19,.3,(.5,-.2,-.05),mat('#3a1418',.6,bump=.1),(0,0,-.05),bev=.1); tube([(5,-6.4,.5),(9.6,-3,.5)],.26,mat('#101014',.2,coat=1)); lights(1,'#ffb868'); D3((0,-.6,0),56,17)
@sc
def rekawiczka():
    sys.path.insert(0,'/tmp/mh'); import cast2 as C
    ob=set(bpy.data.objects); a=C.Av('Business_Female_03'); s_=a; I=[a.B.index(b) for b in a.B if b=='Bip01 L Hand' or a.under(b,'Bip01 L Hand')]; P={}
    fa=a.B.index('Bip01 L Forearm'); G=a.rest[a.B.index('Bip01 L Hand')]; w=a.W[:,I].sum(1); ax=np.array(G.to_3x3().col[0]); h0=np.array(G.translation); t=(a.V-h0)@ax; keep=[i for i,f in enumerate(a.F) if 'body' in a.M[i] and (w[f].sum()/len(f)>.35 or (a.W[f][:,fa].mean()>.2 and t[f].min()>-.075)) and t[f].min()>-.085 and np.linalg.norm(a.V[f]-h0,axis=1).max()<.26]
    ix=sorted({i for k in keep for i in a.F[k]}); m={v:i for i,v in enumerate(ix)}; V=a.V[ix]-h0; F=[[m[i] for i in a.F[k]] for k in keep]
    fi=np.array(a.rest[a.B.index('Bip01 L Finger1')].translation)-np.array(a.rest[a.B.index('Bip01 L Finger4')].translation); y=fi-ax*(fi@ax); y/=np.linalg.norm(y); z=np.cross(ax,y); V=np.c_[V@ax,V@y,V@z]*72; V[:,2]*=.62; V[:,2]-=np.percentile(V[:,2],1)
    tip=np.clip((V[:,0]-8.5)/3.5,0,1); me=bpy.data.meshes.new('g'); me.from_pydata(V.tolist(),[],F); ca=me.color_attributes.new('k','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.repeat(tip,4).astype(np.float32)); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.update(); o=bpy.data.objects.new('g',me); bpy.context.collection.objects.link(o); o.rotation_euler=(0,0,.62); o.location=(-5.2,-4.2,.25)
    q=o.modifiers.new('w','WELD'); q.merge_threshold=.02; q.merge_threshold=.12; q=o.modifiers.new('g','SOLIDIFY'); q.thickness=.25; q.offset=-1; q=o.modifiers.new('r','REMESH'); q.mode='VOXEL'; q.voxel_size=.09; q.use_smooth_shade=True; q=o.modifiers.new('sm','SMOOTH'); q.factor=.5; q.iterations=14; tx=bpy.data.textures.new('n','CLOUDS'); tx.noise_scale=1.4; q=o.modifiers.new('d','DISPLACE'); q.texture=tx; q.strength=.22; q.mid_level=.5
    M=mat('#0b090c',.34,coat=.25,bump=.12); M=M.copy(); nt=M.node_tree; b=nt.nodes['Principled BSDF']; at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='k'; no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2; no.inputs['Detail'].default_value=8; mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0]); m0=nt.nodes.new('ShaderNodeMapRange'); m0.inputs[1].default_value=8.5; m0.inputs[2].default_value=12; nt.links.new(sx.outputs[0],m0.inputs[0]); nt.links.new(m0.outputs[0],mu.inputs[0]); nt.links.new(no.outputs['Fac'],mu.inputs[1]); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.004,.0035,.005,1); mx.inputs[7].default_value=(.42,.40,.37,1); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.18; mr.inputs[2].default_value=.62; nt.links.new(mu.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],b.inputs['Base Color']); me.materials.append(M)
    box(60,60,1,(0,0,-.5),mat('#4a5558',.45,.5,bump=.12)); [box(60,.5,.5,(0,y_,.1),STEEL(),bev=.1) for y_ in(-10.5,10.5)]; cyl(.7,.3,(9.5,-8.6,.1),STEEL(),n=20); cyl(.7,.3,(-9.5,8.6,.1),STEEL(),n=20); lights(1.25,'#ffd0a0','#7ac8e8','#ff3a50'); D3((0,0,.5),60)
if __name__=='__main__':
    sca=int(sys.argv[2]); spp=int(sys.argv[3])
    for n in sys.argv[1].split(','):
        try:
            random.seed(5); reset(); world(.05,'#1a3a44'); S[n](); s=bpy.context.scene; s.camera.data.lens*=(1 if n in ('kapelusz','znicz') else .86); s.render.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.max_bounces=6; s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('TH','2')); s.render.resolution_percentage=sca; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.filepath=f'/tmp/mh/clue/{n}.png'; bpy.ops.render.render(write_still=True); print('OK',n,flush=True)
        except Exception as e: print('BLAD',n,repr(e)[:200],flush=True)
