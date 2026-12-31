# zbliżenia dowodów z nowych lokacji
import sys; sys.path.insert(0,'/tmp/mh')
src=open('/tmp/mh/r_clue.py').read().split("if __name__=='__main__':"); exec(src[0]); REK=S['rekawiczka']; S.clear()
def klucz(x,y,r,z=.35,m=None,k=1):
    m=m or mat('#8a7a5a',.3,1,rvar=.15); e=bpy.data.objects.new('k',None); bpy.context.collection.objects.link(e); e.location=(x,y,z); e.rotation_euler=(.03,.05,r); e.scale=(k,)*3
    t=tube([(1.15*cos(a),1.35*sin(a),0) for a in [i*pi/16 for i in range(33)]],.3,m); t.parent=e; cyl(.32,6.6,(4.5,0,0),m,(0,pi/2,0),n=20,par=e); cyl(.5,.5,(1.7,0,0),m,(0,pi/2,0),n=20,par=e); box(1.7,1.7,.32,(6.8,-.95,0),m,bev=.05,par=e); box(.4,.7,.4,(6.6,-1.7,0),mat('#000000',.9),bev=0,par=e); return e
@sc
def dyzur(): box(60,60,1,(0,0,-.6),dirt_('#24382f'),bev=0); box(15.4,20,1,(.2,-.2,.4),mat('#16241e',.55,bump=.2),(0,0,-.05),bev=.15); page('dyzur',12.8,17.6,0,0,.98,-.05); tube([(6.9,9,1),(7.6,4,1.1),(6.8,-2,1.05),(7.4,-9.6,.9)],.14,mat('#8a1c20',.6)); tube([(4.6,-7.4,1.4),(9.4,-4,1.4)],.3,bl()); lights(1,'#ffc880','#17c8a0','#3a7aff'); D3((0,-.4,.6),56,17)
def dirt_(c): return mat(c,.7,bump=.2,scale=3,var=.4)
@sc
def klucze():
    box(60,60,1,(0,0,-.5),mat('#3a4a42',.4,.5,bump=.1),bev=0); grid(15,10,imat('n_depozyt',r=.8,bump=.08),lambda a,b,u,v:(a,b,.35+.5*sin(pi*u)*sin(pi*v)+.15*fb(a*.2,b*.2)),50,40,(-.6,1.6,.05),(0,0,.09)); klucz(-1.4,-5.2,-.02,.5,mat('#c8a45a',.38,.8,rvar=.1)); klucz(-1.3,-5.7,-.42,.95,mat('#b8bcc0',.4,.7,rvar=.1),.85); area((2,-13,5),(2,-6,0),700,'#ffe0b0',3); tube([(-2.6+1.5*cos(a),-5.2+1.5*sin(a),.8+.35*sin(a*2)) for a in [i*pi/12 for i in range(25)]],.13,STEEL()); tube([(-3.8,-4.6,.6),(-6,-2.6,.4),(-7.6,-2.2,.5),(-7.4,.4,.7)],.08,mat('#c8b48a',.9)); lights(1.05,'#ffd090','#17c8a0','#3a7aff'); D3((.6,-1.6,0),46,18)
@sc
def bilety():
    box(60,60,1,(0,0,-.6),mat('#4a2c1a',.6,bump=.5,scale=4,var=.4),bev=0); [grid(12.4,5.7,imat('n_'+t,r=.75,bump=.05),lambda a,b,u,v:(a,b,.1+.25*(abs(a)/6.2)**3),30,10,(x,y,z),(0,0,r)) for t,x,y,z,r in (('bilet',-.6,4.2,.02,.22),('bilet',.5,.6,.2,.02),('bilet2',-.3,-3.6,.38,-.13))]; [box(1.6,24,.3,(x,0,.0),mat('#2a160c',.5),bev=.1) for x in(-9.4,9.4)]; [box(2.2,1.6,.4,(x,-6,.2),BR(),bev=.1) for x in(-9.4,9.4)]; lights(1.05,'#ffc080','#3a8ae0','#ff5a50'); D3((-.6,0,0),47)
@sc
def notes(): desk(); box(13.6,18.4,.8,(.2,-.2,.35),mat('#5a1c1c',.55,bump=.2),(0,0,.07),bev=.15); page('notes',12.2,16.9,0,0,.8,.07); [tube([(-6+.0*i,8.2-i*1.5,.9),(-6.7,8.2-i*1.5,.7)],.13,STEEL()) for i in range(0)]; box(3.4,1.2,1,(7.6,6.8,.5),mat('#1a1c1e',.4,.4),(0,0,.4),bev=.2); pencil(8,-3,1.2,'#7a1c20'); lights(1,'#ffc080','#3a8ae0','#ff5a50'); D3((0,-.4,.5),56,17)
@sc
def czek():
    box(60,60,1,(0,0,-.5),mat('#2a120c',.12,coat=1,bump=.05,scale=2,var=.3),bev=0); box(17,8.6,.7,(.2,-.1,.3),mat('#1c2a24',.45,bump=.2),(0,0,.06),bev=.15); grid(16,6.95,imat('n_czek',r=.75,bump=.05),lambda a,b,u,v:(a,b,.72+.25*(u**6)),40,10,(0,.1,.02),(0,0,.06)); tube([(-2,-6.4,.4),(5,-5.2,.4)],.36,BR()); cyl(.12,1,(5.5,-5.1,.4),BR(),(0,pi/2,.17),r2=.3); [cyl(1.1,.14,(7+i*.7,5.4+.8*(i%2),.1+i*.13),BR(),n=40) for i in range(4)]; lights(1.05,'#ffc070','#3a8ae0','#ff6a40'); D3((0,-.2,.3),41,16)
@sc
def prawa():
    REK(); [setattr(o,'scale',(o.scale[0],-o.scale[1],o.scale[2])) for o in bpy.data.objects if o.data and o.data.name.startswith('g') and o.type=='MESH' and len(o.modifiers)>3]
    for o in list(bpy.data.objects):
        if o.type=='MESH' and len(o.modifiers)>3:
            o.rotation_euler=(0,0,.45); o.location=(-6,-2.4,.3); m=o.data.materials[0]; b=m.node_tree.nodes['Principled BSDF']; [m.node_tree.links.remove(l) for l in list(b.inputs['Base Color'].links)]; b.inputs['Base Color'].default_value=(.005,.0045,.006,1); [m.node_tree.links.remove(l) for l in list(b.inputs['Roughness'].links)]; b.inputs['Roughness'].default_value=.52; b.inputs['Coat Weight'].default_value=0; b.inputs['Specular IOR Level'].default_value=.35
        elif o.type in('MESH','LIGHT','CAMERA'): bpy.data.objects.remove(o)
    v=mat('#5a1424',.95,bump=.3,scale=6,var=.3,sheen=.8); box(60,60,1,(0,0,-.5),v,bev=0); w=mat('#2a120a',.15,coat=1,bump=.05); box(24,1.2,5,(0,9.4,1.6),w,bev=.15); box(1.2,24,5,(-10.8,0,1.6),w,bev=.15); lathe([(1.2,0),(1.3,1.8),(.5,2.4),(.5,3.4)],mat('#c8a050',.05,trans=.7,coat=1),(5.6,5.6,0),n=28); [ball(.34,(4.6+1.9*cos(a),-4.6+1.5*sin(a),.34),mat('#e8e0d0',.15,coat=1)) for a in [i*2*pi/20 for i in range(20)]]; lights(1.7,'#ffd8b0','#9ad0f0','#ff8a70'); area((0,-14,12),(0,0,0),650,'#ffe8d0',4); D3((0,.4,.5),50)
@sc
def lilie():
    st=mat('#1c2224',.18,bump=.12,scale=3,var=.4,coat=.8); box(60,60,1,(0,0,-.5),st,bev=0); decal('n_kwiaty',12,8.4,(1,-3.2,.22),(.0,0,.08),r=.75); box(12,8.4,.1,(1,-3.2,.14),mat('#e0dac8',.8),(0,0,.08),bev=.02); pt=mat('#f2eee2',.45,sss=.2,bump=.06,scale=4)
    def lil(x,y,z,s,r):
        e=bpy.data.objects.new('l',None); bpy.context.collection.objects.link(e); e.location=(x,y,z); e.rotation_euler=r; e.scale=(s,)*3
        for i in range(6):
            q=i*pi/3; o=grid(1,1,pt,lambda a,b,u,v:((.35+3.6*v)*cos(q)-(u-.5)*1.9*sin(pi*min(1,v*.93+.05))**.8*sin(q),(.35+3.6*v)*sin(q)+(u-.5)*1.9*sin(pi*min(1,v*.93+.05))**.8*cos(q),2.1*v**.6-1.5*max(0,v-.55)**1.4*2+.5*abs(u-.5)*2*sin(pi*v)+.12*(i%2)),10,18,par=e); o.modifiers.new('s','SOLIDIFY').thickness=.05
            tube([(0,0,.2),(.5*cos(q+.5),.5*sin(q+.5),1.6),(1.0*cos(q+.5),1.0*sin(q+.5),2.6)],.05,mat('#a8c07a',.5)).parent=e; ball(.2,(1.05*cos(q+.5),1.05*sin(q+.5),2.7),mat('#9a4a14',.8),(1.7,.7,.7),(0,0,q),par=e)
    lil(-5.4,4.4,1.2,1.05,(.35,.1,.3)); lil(1.6,6.4,1.4,1.1,(.5,-.1,1)); lil(7,3.6,1,.9,(.4,.35,.6)); [tube([(x,y,.6),(x*.6,y+5,.5),(x*.4,y+10,.4)],.22,mat('#2c5a2a',.5)) for x,y in((-5.4,4.4),(1.6,6.4),(7,3.6))]; drops(200,lambda:(random.uniform(-9,9),random.uniform(-9,6),.02),.03,.12,axis='z') if 0 else [ball(random.uniform(.05,.2),(random.uniform(-10,10),random.uniform(-9,3),.02),mat('#ffffff',.02,trans=1,ior=1.33),(1,1,.45),n=12) for _ in range(150)]; lights(1.05,'#dfe8ff','#3a8ae0','#ff4a30'); D3((.4,.6,.6),52,17,-13)
@sc
def znicz():
    st=mat('#1c2224',.18,bump=.12,scale=3,var=.4,coat=.8); box(60,60,1,(0,6,-.5),st,bev=0); box(26,2,26,(0,9,10),st,bev=.6); lathe([(3.2,0),(3.5,.8),(2.7,1.5),(3.4,3),(3.5,7.6),(2.6,9),(2.6,9.2),(2.4,9.2),(2.4,8.9),(3.3,7.5),(3.2,3),(2.4,1.8),(.01,1.7)],mat('#c8141a',.06,trans=.92,coat=.6),(0,0,0)); cyl(2.3,3,(0,0,3.6),mat('#f0e0c0',.5,sss=.4),n=40); lathe([(.5,0),(.62,.7),(.3,1.6),(.02,2.5)],emat('#ffb050',28),(0,0,5.3),n=20); lathe([(2.9,0),(3,.4),(2.6,1.2),(1,2.4),(.9,3),(.01,3)],BR(),(0,0,9.1)); [cyl(.3,.5,(1.9*cos(a),1.9*sin(a),10.2),mat('#000000',.9),(pi/2,0,a+pi/2),n=12) for a in [i*pi/4 for i in range(8)]]
    g=grid(4.6,2.37,imat('n_znicz',r=.8),lambda a,b,u,v:(3.62*sin(a/3.62),-3.62*cos(a/3.62),b),24,4,(0,0,5.0)); d=bpy.data.lights.new('p','POINT'); d.energy=420; d.color=(1,.45,.2); d.shadow_soft_size=.5; o=bpy.data.objects.new('p',d); bpy.context.collection.objects.link(o); o.location=(0,0,7.4); [ball(random.uniform(.05,.2),(random.uniform(-10,10),random.uniform(-8,6),.02),mat('#ffffff',.02,trans=1,ior=1.33),(1,1,.45),n=12) for _ in range(150)]; [grid(1.6,1,mat('#4a3014',.7),lambda a,b,u,v:(a,b,.2*sin(a*2)),6,4,(random.uniform(-9,9),random.uniform(-6,4),.12),(0,0,random.uniform(0,6))) for _ in range(7)]; area((-9,-12,12),(0,0,5),700,'#ffe8d0',3); area((11,-6,9),(0,0,5),900,'#3a8ae0',3); cam((2.5,-21,9.5),(0,0,5.3),52,5,(900,900),exp=.15)
exec("if __name__=='__main__':"+src[1])
