# widoki z okien. python widoki.py NAZWA procent próbki -> /tmp/mh/widok/okno_*.png
from iso import *
import iso
def kam(loc,to,lens,fs=0,foc=None):
    global C; s=bpy.context.scene; d=bpy.data.cameras.new('c'); d.lens=lens; d.clip_end=9000; d.clip_start=.5; o=bpy.data.objects.new('c',d); s.collection.objects.link(o); s.camera=o; o.location=loc; look(o,to); C=o
    if fs: d.dof.use_dof=True; d.dof.aperture_fstop=fs; d.dof.focus_distance=foc
def rama(w=7.6,h=9,c='#2a1c12',dz=0,sl=1,pop=1,parapet=1,odl=18,zal=0,krople=260,swiatlo=('#ffb060',60)):
    """okno przypięte do kamery: futryna, szczebliny, parapet, krople na szybie"""
    e=bpy.data.objects.new('ok',None); bpy.context.collection.objects.link(e); bpy.context.view_layer.update(); f=C.rotation_euler.to_quaternion()@Vector((0,0,-1)); yaw=math.atan2(f.y,f.x)-pi/2; e.rotation_euler=(0,0,yaw); e.location=Vector(C.location)+Vector((f.x,f.y,0)).normalized()*odl+Vector((0,0,dz+f.z/math.hypot(f.x,f.y)*odl))
    m=dirt(c,'#0c0806',.45,2); W,H=w,h; mu=mat('#1a1614',.9,bump=.3)
    def b(*a,**k): return box(*a,par=e,**k)
    [b(1,1.4,2*H+2,(q*(W+.5),0,0),m,bev=.15) for q in(-1,1)]; b(2*W+2,1.4,1,(0,0,H+.5),m,bev=.15); b(2*W+2,1.4,1,(0,0,-H-.5),m,bev=.15)
    if sl==1: b(.7,.9,2*H,(0,0,0),m,bev=.12); b(2*W,.9,.55,(0,0,H*.34),m,bev=.12)
    if sl==2: b(2*W,.9,.8,(0,0,H*.2),m,bev=.12)
    [b(30,1.6,60,(q*(W+16),.6,0),mu) for q in(-1,1)]; [b(90,1.6,30,(0,.6,q*(H+16)),mu) for q in(-1,1)]
    if parapet: b(2*W+5,4.5,.7,(0,-2.2,-H-1),m,bev=.2)
    g=bpy.data.lights.new('w','AREA'); g.energy=swiatlo[1]*16; g.color=srgb(swiatlo[0])[:3]; g.size=5; o=bpy.data.objects.new('w',g); bpy.context.collection.objects.link(o); o.parent=e; o.location=(-7,-11,-2); o.rotation_euler=(Vector((0,0,-4))-o.location).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
    if krople:
        q=mat('#ffffff',.02,trans=1,ior=1.33); o0=ball(1,(0,0,-9000),q,n=12)
        for _ in range(krople):
            r=.03+.11*random.random()**3; x,z=R(-W,W),R(-H,H); d=bpy.data.objects.new('d',o0.data); bpy.context.collection.objects.link(d); d.parent=e; d.location=(x,.3,z); d.scale=(r,r*.45,r*R(1,1.7))
            if random.random()<.12: l=R(.8,2.6); d=bpy.data.objects.new('d',o0.data); bpy.context.collection.objects.link(d); d.parent=e; d.location=(x+R(-.03,.03),.3,z+l/2); d.scale=(r*.32,r*.2,l/2)
    if zal:
        sz=mat('#3a4044',.45,.3)
        for i in range(zal): b(2*W,.95,.07,(0,-1.1,H-.4-i*.78),sz,rot=(.5,0,0),bev=0)
        [nx(tube([(q*W*.6,-1.1,H),(q*W*.6,-1.1,H-.4-zal*.78)],.03,mat('#c0b8a0'))) for q in(-1,1)]
    return e
OKNA=['#ffc87a','#ffc87a','#ffb45a','#7adfff','#ff9a5a']
def blok(x,y,w,d,h,z=0,c='#2c3a44',p=.34,sc=1,dach=1,km=1.6):
    box(w,d,h,(x,y,z+h/2),dirt(c,'#10161a',.75,.6),bev=0); sx,sz=4.6*sc,6.4*sc; n=max(1,int((w-1.5*sc)/sx)); sx=(w-1.2*sc)/n; G_={}
    def q(k,x0,x1,z0,z1,yy): V,F=G_.setdefault(k,([],[])); i=len(V); V+=[(x0,yy,z0),(x1,yy,z0),(x1,yy,z1),(x0,yy,z1)]; F.append((i,i+1,i+2,i+3))
    for k in range(int((h-3*sc)/sz)):
        for j in range(n):
            xx,zz=x-w/2+.6*sc+(j+.5)*sx,z+4.4*sc+k*sz; on=random.random()<p; f=y-d/2; a,b=1.05*sc,1.75*sc
            q('rama',xx-a-.3*sc,xx+a+.3*sc,zz-b-.3*sc,zz+b+.3*sc,f-.1); q((random.choice(OKNA),round(R(.4,km),1)) if on else 'ciemne',xx-a,xx+a,zz-b,zz+b,f-.2)
            q('krzyz',xx-.1*sc,xx+.1*sc,zz-b,zz+b,f-.3); q('krzyz',xx-a,xx+a,zz+b*.3,zz+b*.3+.18*sc,f-.3)
            if on and random.random()<.5: q('zaslona',xx-a,xx-a*.35,zz-b,zz+b,f-.25); q('zaslona',xx+a*.35,xx+a,zz-b,zz+b,f-.25)
    M_={'rama':mat('#565650',.8),'ciemne':mat('#0c161e',.3),'krzyz':mat('#1a1814',.7),'zaslona':mat('#7a4a28',.9,emit=.25)}
    for k,(V,F) in G_.items(): nx(mesh(V,F,M_[k] if isinstance(k,str) else emat(*k),sm=False))
    if dach:
        box(w+.8*sc,d+.8*sc,.8*sc,(x,y,z+h),mat('#12181c',.8),bev=0)
        for _ in range(2): xx=x+R(-.35,.35)*w; box(2*sc,2*sc,R(3,6)*sc,(xx,y-d*.2,z+h+2*sc),mat('#2a2422',.9),bev=0)
        xx=x+R(-.3,.3)*w; nx(tube([(xx,y,z+h),(xx,y,z+h+9*sc)],.14*sc,mat('#0c0e10'),res=1)); [nx(tube([(xx-1.6*sc,y,z+h+q*sc),(xx+1.6*sc,y,z+h+q*sc)],.09*sc,mat('#0c0e10'),res=1)) for q in(6.5,7.6,8.7)]
def niebo(c='#16303e',k=.5,ksiezyc=None):
    world(k,c); w=bpy.context.scene.world.node_tree; N=w.nodes; L=w.links; t=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3.2; n.inputs['Detail'].default_value=9; m=N.new('ShaderNodeMapping'); m.inputs['Scale'].default_value=(1,1,3.4); L.new(t.outputs['Generated'],m.inputs[0]); L.new(m.outputs[0],n.inputs[0]); q=N.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].position=.42; q.color_ramp.elements[1].position=.72; a=srgb(c); q.color_ramp.elements[0].color=tuple(x*.28 for x in a[:3])+(1,); q.color_ramp.elements[1].color=a; L.new(n.outputs[0],q.inputs[0]); L.new(q.outputs[0],N['Background'].inputs[0])
def latarnia(x,y,z=0,h=30,c='#ffb860',e=9000,d=-4): nx(tube([(x,y,z),(x,y,z+h-3),(x,y+d*.5,z+h),(x,y+d,z+h)],.35,mat('#101416',.4,.6))); nx(box(2.4,1.6,.5,(x,y+d,z+h-.3),emat(c,26),bev=.15)); al((x,y+d,z+h-.9),(x,y+d,z),e,c,2,2)
def auto(x,y,c='#1a2a34',k=1): box(26,11,5,(x,y,4.2),mat(c,.15,.5,coat=1),bev=1.4); box(14,9.6,4.4,(x-k,y,8.2),mat('#0a1216',.05,.3,coat=1),bev=1.7); [cyl(2.4,11.6,(x+a*8.6,y,2.4),mat('#060708',.7),(pi/2,0,0),bev=.3,n=24) for a in(-1,1)]; [nx(box(.3,2.4,.9,(x+13*k,y+q*3.4,5),emat('#fff0c8',16),bev=.1)) for q in(-1,1)]; al((x+14*k,y,5),(x+40*k,y,0),5200,'#ffe6b0',7,2)
def okno_biuro():
    niebo('#12323e',.55); a=dirt('#23282c','#0a0c0e',.14,.3,bump=.4,rv=.12,coat=.5,bs=30); box(700,90,1,(0,95,-.5),a,bev=0); [box(700,22,1.6,(0,y,0),tiles('#3e4646','#343c3c',5,.2,.03,.6),bev=.1) for y in(60,152)]
    blok(-128,200,90,60,150,c='#2e3a40',sc=1.5); blok(72,200,76,60,112,c='#3a302c',sc=1.5); blok(150,206,70,60,170,c='#26343e',sc=1.5); blok(-34,196,98,60,96,c='#34302e',sc=1.5,p=.2)
    random.seed(8); [blok(-260+i*52,330+R(0,60),R(36,50),40,R(150,260),c='#1c2c38',sc=1.8,p=.3) for i in range(11)]
    # reklama firmy Pamięć na dachu naprzeciwka
    box(92,2,50,(-34,182,126),mat('#0c1418',.4,.5),bev=.5); decal('w_reklama',88,46,(-34,180.6,126),(pi/2,0,0),emit=2.5,r=.2); [nx(tube([(-34+q*34,186,96),(-34+q*34,186,108)],.8,mat('#14181a',.5,.6),res=1)) for q in(-1,0,1)]; al((-34,172,128),(-34,90,0),90000,'#2ad8f0',80,40)
    
    for sx,sy,sc_ in((-30,163,'#ffb45a'),(72,167,'#ff6a8a')):
        box(26,1,16,(sx,sy,10),emat(sc_,.7),bev=0); [box(1,1.6,17,(sx+q*6.5,sy-.4,10),mat('#14100e',.5),bev=.1) for q in(-2,-1,0,1,2)]; box(28,1.6,3.4,(sx,sy-.5,3),mat('#1c1612',.6),bev=.1); mesh([(sx-15,sy-1,20),(sx+15,sy-1,20),(sx+15,sy-8,16.4),(sx-15,sy-8,16.4)],[(0,1,2,3)],mat('#5a1c22',.8),sm=False); decal('w_bar',26,13.6,(sx,sy-.62,11),(pi/2,0,0),emit=1.6,r=.5); al((sx,sy-6,14),(sx,sy-22,0),24000,sc_,20,6)
    [latarnia(x,148,0,34,e=26000,d=-9) for x in(-96,-4,92)]; auto(34,104,k=-1)
    random.seed(2); kam((0,-4,70),(-10,120,62),30); rama(7.6,8.6,sl=2,zal=0,dz=.4,krople=200)
    al((-60,90,150),(-40,190,50),160000,'#6a9ab8',70); al((70,90,20),(70,190,60),60000,'#ffb070',50)
def okno_nadia():
    # mieszkanie Nadii jest nad barem: okno wychodzi na ulicę, na dole stoi samochód detektywa, naprzeciwko kamienice
    import r_ulica; r_ulica.f(); S=bpy.context.scene; [bpy.data.objects.remove(o) for o in list(S.objects) if o.type=='CAMERA']
    bpy.context.view_layer.update()
    for o in list(S.objects):   # słup latarni zasłaniałby samochód; jej światło zostaje
        if o.type=='MESH':
            B=[o.matrix_world@Vector(c) for c in o.bound_box]
            if min(b.x for b in B)>30 and max(b.x for b in B)<42 and min(b.y for b in B)>3 and max(b.y for b in B)<14: bpy.data.objects.remove(o)
    niebo('#1c2a44',.5); box(400,300,1,(0,-100,-3),mat('#0c1012',.6),bev=0)
    stare=set(S.objects); random.seed(12); box(300,16,1.6,(0,50,.2),tiles('#4a5050','#3c4444',4,.2,.03,.7),bev=.1)
    for x,w,h,c in((-96,62,92,'#33302e'),(-34,60,74,'#3a2e2a'),(28,62,98,'#2c3840'),(92,62,80,'#3a302c')): blok(x,80,w,40,h,c=c,sc=1.25,p=.3,km=2)
    for x,c in((-34,'#ffb45a'),(28,'#58d8e8')):
        box(24,1,13,(x,60,8),emat(c,.6),bev=0); [box(.9,1.6,14,(x+q*6,59.4,8),mat('#14100e',.5),bev=.1) for q in(-2,-1,0,1,2)]; box(26,1.6,3,(x,59.3,2),mat('#1c1612',.6),bev=.1); mesh([(x-14,59,17),(x+14,59,17),(x+14,52,13.8),(x-14,52,13.8)],[(0,1,2,3)],mat('#5a1c22',.8),sm=False); al((x,54,12),(x,40,0),14000,c,18,6)
    for x in(-64,62): latarnia(x,44,0,32,e=22000,d=-7)
    e=bpy.data.objects.new('obrot',None); bpy.context.collection.objects.link(e); e.rotation_euler=(0,0,pi)
    for o in set(S.objects)-stare-{e}:
        if o.parent is None: o.parent=e
    al((-14,30,24),(-14,0,0),26000,'#ff3a98',26,4)
    random.seed(3); kam((22,29,60),(35,-34,8),33); rama(9.4,10.6,c='#3a2a1e',dz=.1,sl=2,krople=130,swiatlo=('#ff9a50',70))
def drzewo(x,y,h,z=0):
    m=mat('#2c241e',.95,bump=.8,scale=3,var=.4)
    def g(p,d,l,r,n):
        q=p+d*l; t=tube([p,(p+q)/2+Vector((R(-.06,.06),R(-.06,.06),R(-.03,.05)))*l,q],r,m,res=1); nx(t)
        if n==0: return
        for i in range(3 if n>2 else 2+(random.random()<.5)):
            v=(d+Vector((R(-.85,.85),R(-.85,.85),R(-.1,.55)))).normalized(); g(p+d*l*R(.7,1),v,l*R(.62,.84),r*.6,n-1)
    g(Vector((x,y,z)),Vector((.04,0,1)),h*.3,h*.028,6)
def okno_sadowa():
    niebo('#274258',.75); random.seed(11); a=dirt('#2c3236','#0e1214',.16,.3,bump=.35,rv=.12,coat=.5,bs=30); box(600,80,1,(0,92,-.5),a,bev=0); [box(600,24,1.6,(0,y,0),tiles('#565c5a','#4a504e',5,.25,.03,.5),bev=.1) for y in(40,144)]
    [box(600,.7,.3,(0,y,.1),STEEL(),bev=0) for y in(84,91,104,111)]
    for x,w,h,c in((-118,84,84,'#4a3e36'),(-30,86,70,'#3c464a'),(60,88,92,'#4a4238'),(150,86,76,'#36424a')): blok(x,186,w,50,h,c=c,sc=1.5,p=.3)
    drzewo(-24,138,96); cyl(7,1.2,(-24,138,.9),mat('#2a211a',.95),n=24)
    al((-60,104,14),(-24,138,62),70000,'#ffc890',10); al((0,40,120),(20,186,50),190000,'#7aa2c0',80)
    # przystanek tramwajowy
    x,y=26,142; st=mat('#1e2a2c',.35,.6); [box(.8,.8,23,(x+q*17,y+w*4,12),st) for q in(-1,1) for w in(-1,1)]; box(40,13,1.2,(x,y,24),st,bev=.2); nx(box(37,11,.3,(x,y,23.2),emat('#dfefff',3.4),bev=0)); nx(box(33,.2,17,(x,y+4.4,12.6),mat('#6a8a8c',.05,alpha=.35),bev=0)); box(28,3.4,.8,(x,y+1.6,6),mat('#6a4a30',.6),bev=.1); [box(1,3,5,(x+q*11,y+1.6,3),st) for q in(-1,1)]; al((x,y,22.6),(x,y-4,0),16000,'#dff0ff',34,10)
    box(.7,.7,31,(x+25,y-6,15),st); cyl(4.2,.7,(x+25,y-6.5,29),mat('#c82a2a',.35),(pi/2,0,0),n=40); cyl(3.3,.8,(x+25,y-6.55,29),mat('#e8e2d0',.5,emit=.3),(pi/2,0,0),n=40); decal('w_t',4,4,(x+25,y-7.05,29),(pi/2,0,0),alpha=True,emit=.1); decal('w_sadowa',24,4,(x,y-6.8,26.4),(pi/2,0,0),emit=1.2); box(26,.6,5,(x,y-6.4,26.4),st)
    latarnia(-66,130,0,40,e=30000,d=-8); latarnia(104,130,0,40,e=24000,d=-8); [nx(tube([(-300,q,52),(300,q,52)],.16,mat('#06080a'),res=1)) for q in(87,108)]
    random.seed(4); kam((0,-10,46),(4,140,35),35); rama(7.8,8.8,c='#6a6a62',dz=.2,krople=150,swiatlo=('#ffd090',90))
def okno_willa():
    niebo('#1e2c48',.6); random.seed(21); box(5000,2600,1,(0,1500,-1),mat('#0c1216',.8),bev=0)
    al((-200,-100,700),(0,600,0),9e6,'#5a88b8',400)
    # rzeka z odbiciami
    w=mat('#1a2126',.2,bump=.35,scale=.12,coat=.5); siec=[]; n=60
    v=[];
    for i in range(n+1): x=-1500+i*50; y=560+70*sin(x*.004)+.04*x; v+=[(x,y-80,.3),(x,y+80,.3)]
    mesh(v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],w,sm=False)
    rz=lambda x:560+70*sin(x*.004)+.04*x
    for k in range(13):
        y0=300+k*62
        for i in range(30):
            x=-900+i*62+R(-10,10)+(k%2)*30; y=y0+R(-12,12)
            if abs(y-rz(x))<112 or abs(x)>280+y*.62: continue
            H=R(14,30) if y<rz(x) else R(26,70) if k<9 else R(50,150)*(1+.5*(random.random()<.12)); blok(x,y,R(30,48),R(28,40),H,c=random.choice(['#26343e','#332c2a','#2a3034','#1e2e3a']),sc=1.7,p=.36,dach=0,km=3)
    for x in range(-900,900,70):
        for q in(-1,1): nx(ball(1.5,(x,rz(x)+q*88,12),emat('#ffb860',60),n=8))
    # szeroka, mokra ulica w dawnym korycie rzeki: pasy i kilka aut
    for x in range(-900,900,26): nx(box(13,1.6,.3,(x,rz(x),1),mat('#b0a888',.6),rot=(0,0,math.atan(.28*cos(x*.004)+.04)),bev=0))
    for x,q in((-210,-30),(-120,34),(70,-34),(120,30),(250,-26)):
        y=rz(x)+q; box(26,11,8,(x,y,5),mat('#0c1014',.2,coat=1),bev=2); [nx(ball(1.7,(x+(13 if q<0 else -13),y+w*3.6,5),emat('#fff0c8',90),n=8)) for w in(-1,1)]; [nx(ball(1.5,(x-(13 if q<0 else -13),y+w*3.6,5),emat('#ff2a1a',60),n=8)) for w in(-1,1)]; al((x+(16 if q<0 else -16),y,5),(x+(60 if q<0 else -60),y,0),22000,'#ffe6b0',8,3)
    # Nadbrzeżna 7: jedna kamienica zaraz przy rzece, z turkusowym i różowym neonem
    x=-46; y=rz(x)-106; blok(x,y,40,30,62,c='#5a3a30',sc=1.5,p=.35,km=2.6); nx(box(26,1,3.4,(x-2,y-13.6,15),emat('#38ffc8',34),bev=0)); nx(box(26,1,1.4,(x-2,y-13.6,11),emat('#ff3a8a',34),bev=0)); al((x,y-16,16),(x,y-40,0),130000,'#2af0c0',26,8); al((x,y-40,70),(x,y,30),150000,'#ffb880',20)
    # taras
    st=dirt('#8a8478','#3a3832',.7,1.5); box(70,2.6,1.4,(0,15,181.2),st,bev=.2); [lathe([(.5,0),(.9,1.4),(.45,3.4),(.6,4.4),(.45,5)],st,(-33+i*2.6,15,175.6),n=16) for i in range(26)]; al((0,0,196),(0,14,181),900,'#ffb060',6)
    random.seed(4); kam((0,-12,199),(-10,560,-20),40); rama(8.4,9.4,c='#2c1a12',dz=-.4,sl=0,parapet=0,krople=60,swiatlo=('#ffa040',120))
    e=bpy.data.objects['ok']; m=dirt('#2c1a12','#0c0806',.4,2); box(1.1,1,20,(0,0,0),m,bev=.15,par=e); [lathe([(.3,0),(.34,.5),(.1,.9)],BRASS(),(q*1,-.8,-3),par=e,n=16) for q in(-1,1)]
    [grid(6,22,mat('#3a1016',1,sheen=0),lambda x,y,u,t:(x,y,.55*sin(x*2.6+q)),50,8,(q*8.2,-1.6,0),(pi/2,0,0),par=e) for q in(-1,1)]
def okno_schody():
    niebo('#2a4660',.95); random.seed(5)
    # dach naprzeciwko, widziany z dołu, z pozycji leżącego
    d=mat('#232c32',.5,bump=.6,scale=2.4,stretch=(1,.15,1),coat=.3,var=.3); y=150
    blok(-20,y+20,190,40,74,c='#3a3230',sc=2.1,p=.12,dach=0); mesh([(-117,y-2,73),(78,y-2,73),(70,y+30,98),(-109,y+30,98)],[(0,1,2,3)],d,sm=False); box(197,1.6,1.6,(-19,y-2.4,73),mat('#14181a',.4,.5),bev=.3)
    for x,w,h in((-74,9,22),(-10,12,27),(44,8,20)):
        box(w,7,h,(x,y+14,84+h/2),dirt('#5a3c32','#241814',.85,1.4),bev=.1); box(w+1.6,8.6,1.4,(x,y+14,84+h),mat('#2a2624',.9),bev=.1); [lathe([(1.1,0),(1,2.6),(1.2,2.8)],mat('#6a3a28',.8),(x+q*w*.25,y+14,84.6+h),n=14) for q in(-1,1)]
    nx(tube([(18,y+26,96),(18,y+26,126)],.35,mat('#0a0c0e'),res=1)); [nx(tube([(18-q,y+26,z),(18+q,y+26,z)],.2,mat('#0a0c0e'),res=1)) for z,q in((118,6),(121,5),(124,4))]; box(12,5,8,(-44,y+6,84),mat('#2c343a',.6),bev=.2); nx(box(8,.3,5,(-44,y+3.3,84.4),emat('#ffc070',2.2),bev=0))
    nx(tube([(-160,y-30,92),(-40,y-26,84),(120,y-34,96)],.18,mat('#06080a')))
    o=ball(9,(74,520,420),mat('#f2ead2',1,emit=3.2),n=40); nx(o); al((90,60,260),(-20,y,80),900000,'#a8c8e8',60)
    random.seed(4); kam((0,0,20),(6,118,86),30); e=rama(6.8,9.2,c='#4a463e',parapet=0,krople=170,odl=15,swiatlo=('#3ac0a0',50))
def szyba():
    # witryna baru: gotowe zdjęcie wnętrza (fotorealizm/) za mokrą szybą
    world(.25,'#16303a'); random.seed(3); kam((0,-38,0),(0,0,0),30); e=rama(8.6,8.4,c='#161c1c',sl=0,krople=420,swiatlo=('#ff4a9a',70)); nx(decal('w_bar',37,23.8,(-1.2,-12,.2),(pi/2,0,0),emit=1.15))
    al((0,-13,2),(0,-22,-9),900,'#4ad8d0',12,8)
def w_bar():
    witryna(0)
def witryna(okno=1):
    # wnętrze baru z ulicy, przez mokrą szybę; każdy gość przy osobnym stoliku
    src=open('/tmp/mh/r_bar.py').read(); i=src.find("if __name__"); g=dict(globals()); exec(src[:i] if i>0 else src,g); a=g['start']; g['start']=lambda:None; g['bar'](); [bpy.data.objects.remove(o) for o in list(bpy.context.scene.objects) if o.type=='CAMERA']
    world(.25,'#16303a'); random.seed(3); kam((2,-38,19) if okno else (2,-40,13),(4,14,7),30 if okno else 26); okno and rama(8.6,8.4,c='#161c1c',dz=0,sl=0,krople=330,swiatlo=('#ff4a9a',70))
    # goście to te same modele ludzi co w grze; każdy przy osobnym stoliku
    sys.modules['__main__'].__dict__.setdefault('cast2_',1); import h2
    for n,x,y,z,r in GOSCIE: h2.human2(n,'f_sit_chair_idle_neutral_01' if r is not None else 'm_idle_neutral_01',40,(x,y,z),r or 0,None,1)
GOSCIE=[('marek',4,30.8,1.9,0),('nadia',27,18,1.9,1.5),('kania',1.2,-13,0,1.4)]
if __name__=='__main__':
    n,q,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); start(); [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; random.seed(5); globals()[n](); s=bpy.context.scene; r=s.render; r.engine='CYCLES'; c=s.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.max_bounces=6; c.sample_clamp_indirect=4; c.sample_clamp_direct=14; c.transparent_max_bounces=16; r.threads_mode='FIXED'; r.threads=int(os.environ.get('TH','2')); r.resolution_x=r.resolution_y=1080; r.resolution_y=694 if n=='w_bar' else 1080; r.resolution_percentage=q; r.image_settings.file_format='OPEN_EXR'; f=f'/tmp/mh/widok/{n}.exr'; r.filepath=f; bpy.ops.render.render(write_still=True)
    # poświata i ton jak we wnętrzach gry
    im=bpy.data.images.load(f); w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); I=a.reshape(h,w,4)[...,:3].copy(); k=w/1080; hi=np.clip(I-.8,0,10)
    for sg,g in((2,.25),(8,.15),(26,.1),(70,.06)): I=I+cv2.GaussianBlur(hi,(0,0),sg*k)*g
    o=bpy.data.images.new('o',w,h,float_buffer=True); b=np.ones((h,w,4),np.float32); b[...,:3]=I; o.colorspace_settings.name='Linear Rec.709'; o.pixels.foreach_set(b.ravel()); s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=float(os.environ.get('EV','.6')); r.image_settings.file_format='PNG'; o.save_render(f'/tmp/mh/widok/{n}.png',scene=s); print('OK',n,flush=True)
