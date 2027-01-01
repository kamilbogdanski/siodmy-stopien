# zbliżenia rzeczy, na których coś widać: ramki, rysunki, plakat, telewizor, telefon. python obrazki.py nazwa,nazwa procent próbki -> clue/
src=open('/tmp/mh/r_clue.py').read(); i=src.index("if __name__=='__main__'"); exec(src[:i]); S.clear()
R=random.uniform
def sciana(c='#4a5a54',c2=None,k=.3): box(80,1,70,(0,.5,0),mat(c,.85,bump=k,scale=2.5,var=.35),bev=0); c2 and [box(.16,.06,70,(x*2.2,-.02,0),mat(c2,.8),bev=0) for x in range(-16,17)]
def ramka(img,w,h,x=0,z=0,c='#2a1a10',g=.7,pp=.9,rot=0,metal=0,par=None,szklo=1,gl=.5):
    e=bpy.data.objects.new('r',None); bpy.context.collection.objects.link(e); e.location=(x,-.1,z); e.rotation_euler=(0,rot,0); m=BRASS2() if metal==1 else STEEL() if metal==2 else mat(c,.35,bump=.25,scale=6,var=.3,coat=.4)
    W,H=w+2*pp,h+2*pp; [box(g,gl+.5,H+2*g,(q*(W+g)/2,-gl/2,0),m,bev=.14,par=e) for q in(-1,1)]; [box(W,gl+.5,g,(0,-gl/2,q*(H+g)/2),m,bev=.14,par=e) for q in(-1,1)]
    if metal==1: [box(W+.05,.3,.12,(0,-gl-.1,q*(H/2+g*.15)),m,bev=.05,par=e) for q in(-1,1)]
    if pp: box(W,.1,H,(0,-.1,0),mat('#d8cfb8',.9,bump=.1),bev=0,par=e)
    decal(img,w,h,(0,-.17,0),(pi/2,0,0),par=e,r=.45 if szklo else .8,coat=.5 if szklo else 0); return e
BRASS2=lambda:mat('#8a6528',.34,1,bump=.3,scale=9,rvar=.15)
def swiatla(k=1,warm='#ffb868',cool='#17a8b0',mag='#c83a60'): area((-16,-20,14),(0,0,0),5200*k,warm,4); area((20,-14,2),(0,0,0),2000*k,cool,5); area((-6,-12,-18),(0,0,-4),900*k,mag,5)
K3=lambda to=(0,0,0),lens=62,d=26,x=3,z=2,f=6: cam((to[0]+x,-d,to[2]+z),to,lens,f,(900,900),exp=.1)
@sc
def zdj_nadia():
    sciana('#5a4438','#4e3a30'); ramka('w_f_jezioro',9,6.6,-4.6,4.4,pp=.7); ramka('w_f_sama',4.6,6.1,5.6,4.2,c='#0e0e10',g=.45,pp=.6,rot=.015); ramka('w_f_razem',9.4,6.9,.6,-5.2,c='#6a4a24',g=.6,pp=.5,rot=-.012); swiatla(1.15,mag='#ff3a88'); K3((.4,0,-.5),45,27)
@sc
def rysunki():
    sciana('#7a7460'); import random as q
    for n,x,z,r in(('w_rys1',-1.6,4.4,-.05),('w_rys2',1.7,-4.6,.06)):
        e=bpy.data.objects.new('r',None); bpy.context.collection.objects.link(e); e.location=(x,-.1,z); e.rotation_euler=(0,r,0); grid(11,8.3,imat(n,r=.9,bump=.05),lambda a,b,u,v:(a,b,.12+.7*max(0,abs(a)/5.5-.72)**1.4*(1-v)*2+.1*fb(a*.2,b*.2)),50,50,(0,0,0),(pi/2,0,0),par=e); [cyl(.3,.3,(s*5,-.35,3.7),mat(c,.25,coat=.6),(pi/2,0,0),bev=.08,n=32,par=e) for s,c in((-1,'#b02020'),(1,'#c89020'))]
    swiatla(1,cool='#3a7a90',mag='#806040'); K3((0,0,-.2),50,27)
@sc
def portret():
    sciana('#3e1c20','#34161a'); ramka('n_obraz',9.6,12.8,0,2.6,g=1.5,pp=0,metal=1,szklo=0,gl=.9); m=mat('#d8cfc0',.3,bump=.15,scale=1.5,var=.4,coat=.4); box(40,5,1,(0,-2.4,-7.4),m,bev=.2); box(36,3.4,1,(0,-1.6,-8.4),m,bev=.2); box(40,2,14,(0,-.6,-16),m,bev=.1)
    for x in(-7.6,7.6): lathe([(1,-6.9),(1.05,-6.7),(.3,-6.3),(.28,-4.6),(.6,-4.3),(.45,-4.1)],BR(),(x,-3,0)); cyl(.34,3.2,(x,-3,-2.6),mat('#efe6d0',.5,sss=.4),n=24); ball(.16,(x,-3,-.55),emat('#ffc060',60),(1,1,2.4)); al_=area((x,-3.4,-.4),(0,0,2),160,'#ffb050',.5)
    area((0,-9,17),(0,0,4),2600,'#ffd090',3,1); swiatla(.45); K3((0,0,1.2),58,31,2.4,-.5)
@sc
def zdj_slubne():
    table('#2a140c','#120805'); e=ramka('w_f_slub',9.4,7.2,0,5.9,g=.9,pp=.3,metal=2); e.rotation_euler=(-.16,0,.1); e.location=(0,1,5.6); box(4.4,.16,1,(0,-.86,-4.25),BR(),bev=.05,par=e); decal('w_data',3.9,.84,(0,-.96,-4.25),(pi/2,0,0),par=e,r=.4)
    box(60,1,60,(0,16,10),mat('#2e1c1e',.9,bump=.2),bev=0); lathe([(1.1,0),(1.5,1.6),(.9,4),(1.2,4.6)],mat('#dcd6c8',.15,coat=1),(8,5,0)); [lathe([(.02,0),(.5,.5),(.8,1),(.6,1.5),(.9,1.9)],mat('#c8b0a0',.7,sss=.2),(8+R(-1,1),5+R(-.8,.8),5+R(0,2.2)),rot=(R(-.5,.5),R(-.5,.5),0),n=20) for _ in range(9)]
    area((-12,-14,16),(0,0,5),3600,'#ffb868',4); area((16,-8,8),(0,0,5),1300,'#3a90a8',4); area((6,10,18),(0,4,4),900,'#c83a60',4); cam((3,-22,10.5),(0,1,4.9),60,6,(900,900),exp=.1)
@sc
def sejf():
    sciana('#3e1c20','#34161a'); s=mat('#3a4044',.4,.8,bump=.15,scale=20,rvar=.15); [box(11,.6,.7,(3.4,-.1,-4.4+q*5),mat('#14100e',.8),bev=.05) for q in(-1,1)]; [box(.7,.6,10.6,(3.4+q*5.2,-.1,-4.4),mat('#14100e',.8),bev=.05) for q in(-1,1)]; box(9.8,.9,9.4,(3.4,-.2,-4.4),s,bev=.25); box(8.2,.5,7.8,(3.4,-.75,-4.4),s,bev=.2)
    [box(1,.3,1.3,(1.6+i*1.2,-1.05,-2.9),mat('#0a0c0e',.3),bev=.05) for i in range(4)]; [decal('w_0',.7,1,(1.6+i*1.2,-1.22,-2.9),(pi/2,0,0),alpha=True,emit=.5) for i in range(4)]; cyl(1.5,.5,(3.4,-1.15,-5.8),STEEL(),(pi/2,0,0),n=48,bev=.1); cyl(.5,1,(3.4,-1.6,-5.8),BR(),(pi/2,0,0),n=32,bev=.1); [cyl(.16,1.7,(3.4+1.5*cos(a),-1.7,-5.8+1.5*sin(a)),STEEL(),(0,pi/2-a,0)) for a in(.5,.5+2.094,.5+4.19)]; [cyl(.5,1.6,(-1.1,-.6,-4.4+q*2.8),s,n=24) for q in(-1,1)]
    e=ramka('w_morze',13,10.4,-2.2,3.4,g=1.2,pp=0,metal=1,szklo=0,rot=.24,gl=.9); e.location=(-2.4,-2.1,3.6); swiatla(1.2); area((16,-16,2),(3.4,0,-5),3200,'#ffd8a0',4); K3((1,0,-1),47,28,4)
@sc
def zdj_uscisk():
    sciana('#55635a'); ramka('w_f_uscisk',12.4,9,0,1,c='#1c120c',g=.8,pp=1); box(10.6,.2,1.7,(0,-.25,-7.6),BR(),bev=.08); decal('w_podpis',10,1.3,(0,-.37,-7.6),(pi/2,0,0),r=.4); [cyl(.12,.1,(q*5.05,-.4,-7.6),STEEL(),(pi/2,0,0),n=16) for q in(-1,1)]; swiatla(1.1,'#ffe0a8','#3a90a0','#506a50'); K3((0,0,-.8),58,27)
@sc
def plakat():
    b=mat('#4a2a24',.85,bump=.5,scale=4,var=.4); box(60,1,60,(0,.8,0),mat('#1a1210',.95),bev=0)
    for j in range(-9,10):
        for i in range(-7,8): box(3.3,1,1.25,(i*3.5+(j%2)*1.75,.35+R(-.05,.05),j*1.45),b,bev=.08)
    grid(10.4,15,imat('w_plakat',r=.6,bump=.1),lambda a,b,u,v:(a,b,.15*fb(a*.25,b*.25)+.25+1.6*max(0,u+v-1.72)**1.3),60,80,(0,-.25,0),(pi/2,.025,0)); [box(2.2,.04,.8,(x,-.62,z),mat('#c8b88a',.5,alpha=.75),rot=(0,r,0),bev=0) for x,z,r in((-5,7.2,-.7),(-4.9,-7.2,.7),(5,-7.1,-.8))]; swiatla(1,'#ffb060','#17c8a0','#ff2a80'); area((-18,-8,-2),(0,0,0),1800,'#ff2a80',5); K3((0,0,0),56,28,-4)
@sc
def reklama():
    box(60,1,60,(0,1.6,0),mat('#39322e',.6,bump=.7,scale=1.6,var=.5,coat=.3),bev=0); box(13.2,2.4,18.2,(0,.3,0),mat('#15191b',.3,.7,bump=.1),bev=.35); decal('w_ad',11.4,16.4,(0,-.95,0),(pi/2,0,0),emit=1.15,r=.3); g=mat('#ffffff',.03,trans=1,ior=1.4); [box(.5,.5,17.6,(q*6.1,-1.1,0),mat('#22282a',.3,.8),bev=.1) for q in(-1,1)]; [box(12.6,.5,.5,(0,-1.1,q*8.6),mat('#22282a',.3,.8),bev=.1) for q in(-1,1)]
    drops(420,lambda:(R(-5.8,5.8),-1.02,R(-8.3,8.3)),.02,.13); [tube([(x,-1.02,z),(x+R(-.05,.05),-1.02,z-R(1,3))],.035,g,res=1) for x,z in[(R(-5.5,5.5),R(-4,8)) for _ in range(16)]]; area((-10,-3,0),(-9,1.6,0),500,'#17c8d0',10); area((10,-3,0),(9,1.6,0),500,'#17c8d0',10); swiatla(.5,mag='#ff2a80'); K3((0,0,0),54,31,-5)
@sc
def telewizor():
    table('#3a2012','#180c06'); box(70,1,60,(0,12,10),mat('#2c3432',.9,bump=.3,var=.3),bev=0); w=WOOD('#5a3018','#241006'); box(21,9,15,(0,4,8.4),w,bev=.7); box(19.6,.5,13.6,(0,-.55,8.4),mat('#14120f',.4,coat=.3),bev=.4)
    grid(13.6,10.2,imat('w_tv',emit=2.1,r=.08,coat=1),lambda a,b,u,v:(a,b,.9*(1-(a/8)**2)*(1-(b/6.2)**2)),50,40,(-2.3,-.75,8.6),(pi/2,0,0)); [box(.5,.7,11.4,(-2.3+q*7.1,-.9,8.6),bl(),bev=.2) for q in(-1,1)]; [box(14.6,.7,.5,(-2.3,-.9,8.6+q*5.4),bl(),bev=.2) for q in(-1,1)]
    for z in(12.4,9.6): cyl(1,.9,(7.5,-1.1,z),bl(),(pi/2,0,0),bev=.12,n=40); cyl(.75,.3,(7.5,-1.6,z),BR(),(pi/2,0,0),n=40); box(.14,.2,.7,(7.5,-1.85,z+.25),bl(),bev=0)
    [box(3.1,.2,.18,(7.5,-.85,3.6+i*.5),bl(),bev=.05) for i in range(8)]; [tube([(0,5,15.9),(q*8,6,27)],.09,STEEL(),res=1) for q in(-1,1)]; lathe([(1.5,15.8),(1.2,16.6),(.3,17)],bl(),(0,5,0)); area((-14,-14,20),(0,0,8),4200,'#ffb060',4); area((14,-16,20),(7,0,10),2600,'#ffc080',5); area((-2,-3,8),(-2,-20,2),500,'#3ac0d8',8); area((16,-4,14),(4,0,8),700,'#c83a60',4); cam((3,-27,11.6),(0,0,8.5),45,6,(900,900),exp=.1)
@sc
def telefon():
    desk(); random.seed(2); k=mat('#0b0b0d',.13,bump=.03,coat=1); d=mat('#d8ccb0',.9,bump=.3)
    cyl(8.2,.08,(0,.4,.05),d,n=96); [cyl(.75,.08,(8.4*cos(a),.4+8.4*sin(a),.05),d,n=20) for a in np.linspace(0,2*pi,37)[:-1]]
    V=[];F_=[]; pr=[(5.4,4.9,0),(5.5,5,.5),(5.2,4.6,1.1),(4.3,3.7,2.4),(3.5,2.5,3.7),(3.3,1.9,4.3)]; n=64; dy=[0,0,.1,.5,1,1.2]
    for (a,b,z),y in zip(pr,dy): V+=[(a*math.copysign(abs(cos(t))**.55,cos(t)),y+b*math.copysign(abs(sin(t))**.55,sin(t)),z+.15) for t in np.linspace(0,2*pi,n+1)[:-1]]
    F_=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pr)-1) for i in range(n)]+[tuple(range((len(pr)-1)*n,len(pr)*n))]; mesh(V,F_,k)
    e=bpy.data.objects.new('t',None); bpy.context.collection.objects.link(e); e.location=(0,-3.5,2.9); e.rotation_euler=(.72,0,0)
    cyl(2.75,.3,(0,0,.1),k,n=72,bev=.1,par=e); cyl(2.5,.1,(0,0,.28),mat('#e4dcc6',.5),n=72,par=e); [decal(f'w_c{(i+1)%10}',.62,.62,(1.85*cos(1.05+i*.52),1.85*sin(1.05+i*.52),.345),(0,0,0),par=e,alpha=True,r=.5) for i in range(10)]
    t=STEEL(); tube([(2.5*cos(a),2.5*sin(a),.5) for a in np.linspace(0,2*pi,49)[:-1]],.12,t,cyc=True).parent=e
    for i in range(10): o=tube([(1.85*cos(1.05+i*.52)+.46*cos(a),1.85*sin(1.05+i*.52)+.46*sin(a),.5) for a in np.linspace(0,2*pi,25)[:-1]],.07,t,cyc=True); o.parent=e
    cyl(1.25,.24,(0,0,.45),t,n=48,bev=.06,par=e); cyl(1,.05,(0,0,.6),mat('#efe8d6',.6),n=48,par=e); decal('w_lok',1.3,.65,(0,0,.64),(0,0,0),par=e,alpha=True,r=.6); tube([(2.2*cos(-.5),2.2*sin(-.5),.6),(2.75*cos(-.5),2.75*sin(-.5),.6)],.09,t,res=1).parent=e
    for q in(-1,1): box(.9,2.2,1,(q*2.9,1.4,4.7),k,bev=.25); [cyl(.28,1.2,(q*2.9,1.4+s*.85,5.5),k,bev=.1,n=24) for s in(-1,1)]
    # słuchawka
    tube([(-4.9,1.4,6.3),(-3.4,1.4,7.2),(0,1.4,7.6),(3.4,1.4,7.2),(4.9,1.4,6.3)],.72,k); [lathe([(.02,-1.3),(1.35,-1.25),(1.62,-.8),(1.45,0),(.9,.7),(.02,.95)],k,(q*5,1.4,6.1),rot=(0,q*.35,0)) for q in(-1,1)]
    P=[(-5.3,1.6,5),(-7.2,1,2.4),(-8.6,-1.6,.5),(-6.6,-5,.45),(-3,-6.4,.45),(4,-7,.45),(12,-9,.45)]; tube(P,.2,mat('#3a2a1e',.9,bump=.5,scale=30)); box(7,4.6,.25,(10.5,-2.2,.15),mat('#e8dfc8',.8),(0,0,.5),bev=.03); 0
    box(70,1,60,(0,17,10),mat('#5a4438',.9,bump=.3,var=.3),bev=0); lights(1.5,mag='#ff3a88'); area((-4,-16,12),(0,-2,3),1500,'#ffd8a0',3); cam((5.5,-21,14),(.2,0,3.1),56,6,(900,900),exp=.1)
exec(src[i:].replace("1 if n in ('kapelusz','znicz') else .86","1"))
