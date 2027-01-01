from iso import *
def ntext(t,w,h,loc,rot,c,e): 
    k='n_'+t+c+str(e)
    M=bpy.data.materials.new(k); M.use_nodes=True; N=M.node_tree.nodes; L=M.node_tree.links; I=N['Principled BSDF'].inputs; q=N.new('ShaderNodeTexImage'); q.image=bpy.data.images.load(D+f'tex/n_{t}.png',check_existing=True); I['Base Color'].default_value=(0,0,0,1); I['Emission Color'].default_value=srgb(c); I['Emission Strength'].default_value=e; L.new(q.outputs[1],I['Alpha']); return nx(grid(w,h,M,nx=1,ny=1,loc=loc,rot=rot))
def f():
    start(); a=dirt('#23272a','#0a0c0e',.2,.5,bump=.45,rv=.19,coat=.35,bs=30); box(120,54,2,(0,-12,-1),a,bev=0); box(120,16,1.4,(0,23,.0),tiles('#4a5050','#3c4444',4,.2,.03,.7),bev=.1); box(120,.9,1.6,(0,14.8,.0),mat('#5a6062',.5,bump=.2),bev=.15); box(120,1.6,3,(0,-39.6,-1.2),mat('#0a0d0e',.5))
    [box(7,.7,.06,(-50+i*14,-16,.02),mat('#a09a80',.5),bev=0) for i in range(8)]
    B=dirt('#5a3a30','#241612',.7,1.1); G=dirt('#3f4a4a','#1a2020',.6,1.1)
    wall('x',-60,-4,31,34,G,holes=((-52,-32,7,20),(-24,-13,0,23)),baseh=6,base='#101a1a'); wall('x',-4,60,31,34,B,holes=((8,20,0,25),(28,37,10,22),(43,52,10,22)),baseh=6,base='#1a1210')
    # bar: witryna, drzwi, neon
    box(19.6,.3,12.6,(-42,32,13.5),emat('#16a88c',1.6),bev=0); [box(.5,1,13,(-52+i*5,31.4,13.5),mat('#0c1212',.4,.5),bev=.05) for i in range(5)]; [lathe([(1.4,0),(1.3,3),(0,5)],mat('#03080a'),(-49+i*4.6,31.8,7.4),n=10) for i in range(4)]
    box(10,.6,22,(-18.5,31.8,11),dirt('#3a1416','#120506',.4,2),bev=.1); box(4,.3,8,(-18.5,31.3,15),emat('#ff5a3a',3),bev=.2); al((-18.5,29,16),(-18,14,0),1500,'#ff4a2a',6,8)
    box(38,1.4,8,(-33,30.6,27.5),mat('#0a1012',.4,.4),bev=.4); ntext('neon1',34,7.4,(-33,29.6,27.4),(pi/2,0,0),'#38ffc8',20); neon([(-52,29.6,23.2),(-14,29.6,23.2)],'#ff3a8a',18,.18); al((-33,27,25),(-30,6,0),9500,'#1fe0a8',34,6); al((-33,28,22),(-32,18,0),1700,'#ff3a8a',34,2); haze((-33,26,22),'#12b088',.42); haze((-28,8,2),'#108a78',.22)
    # brama numer 7, domofon
    box(12,.6,25,(14,32,12.5),dirt('#241a14','#0c0806',.35,2,coat=.3),bev=.1); [box(5,.5,20,(14+q*2.9,31.4,11),dirt('#33241a','#120c08',.35,2,coat=.3),bev=.2) for q in(-1,1)]; ntext('seven',4.4,4.4,(14,30.35,28),(pi/2,0,0),'#ffd08a',9); box(6,1,6,(14,31,28),mat('#12181a',.3,.5),bev=.6); al((14,28,25),(14,20,0),2600,'#ffb45a',5,3); haze((14,26,12),'#b07028',.2); box(2.4,.6,4.4,(23,30.7,11),STEEL(),bev=.3); nx(box(1.4,.2,.8,(23,30.3,12.4),emat('#4affd0',6),bev=.1)); pl((23,27,11),'#4affd0',160,.4)
    for x,c in ((32.5,'#d8a04a'),(47.5,'#0c1a20')): box(9,.3,12,(x,32,16),emat(c,1.6) if c[1]=='d' else mat(c,.05,coat=1),bev=0); box(.5,.8,12,(x,31.4,16),mat('#1a120c')); box(9,.8,.5,(x,31.4,17),mat('#1a120c')); box(10.6,2,.8,(x,30.6,9.8),mat('#4a4642',.7),bev=.1)
    al((32.5,29,16),(30,12,0),1300,'#ffb45a',8,10)
    # lewa ściana: wielki ekran
    wall('y',14,31,-60,34,G,trim=1); box(1,14.6,21,(-59.4,22.4,17),mat('#0a1012',.3,.5),bev=.3); tex('ad',13.2,19,(-58.8,22.4,17),(pi/2,0,pi/2),emit=2.4); al((-57,22,17),(-38,4,0),8000,'#2ad8f0',13,18); haze((-54,18,12),'#1490a8',.3)
    # automat telefoniczny
    x,y=-2,25; box(6.4,6.4,.6,(x,y,.9),mat('#20282a',.4,.5)); [box(.6,.6,20,(x+q*2.9,y+w*2.9,11),mat('#5a1a1c',.3,.4,coat=.5),bev=.1) for q in(-1,1) for w in(-1,1)]; box(7,7,1.6,(x,y,21.4),mat('#5a1a1c',.3,.4,coat=.5),bev=.3); nx(box(6.2,.3,1.1,(x,y-3.6,21.4),emat('#ffe6a0',9),bev=.1)); nx(box(5.4,5.4,.2,(x,y,20.4),emat('#ffe6a0',12),bev=0)); g=mat('#9fd0c8',.03,trans=1); nx(box(.15,5.2,17,(x-2.9,y,11),g,bev=0)); box(3,1.4,5,(x,y+2.2,11.5),STEEL(),bev=.3); nx(tube([(x-1.8,y+1.2,12.6),(x-1.8,y+.8,10.2)],.4,mat('#08090a',.2))); pl((x,y-1,17),'#ffe09a',1900,1.2); haze((x,y,11),'#c8a040',.22)
    # latarnia, samochód, śmietnik
    nx(tube([(40,12,0),(40,12,30),(38,9,33),(34,6,33)],.45,mat('#15191b',.4,.6),res=2)); nx(box(4,2,.6,(33,5.4,32.7),emat('#ffc46a',30),bev=.2)); al((33,5.4,32),(30,0,0),9000,'#ffb04a',4,2); haze((32,2,8),'#b87a2a',.24); pl((33,5,20),'#ffb04a',500,1)
    # samochód detektywa (auto.py), przodem do lewej krawędzi kadru
    import auto; A_=auto.samochod((36.5,-22,.1),os.environ.get('AUTKO','buick')); [EXPORT_SKIP.add(o.name) for o in A_ if o.type=='MESH' and max(o.dimensions)<9]
    [al((16,-23+q*6.6,6.2),(-14,-23+q*8,0),2300,'#ffdca8',2.4,.8) for q in(-1,1)]; al((59,-23,8),(64,-23,0),2600,'#ff1a14',1.5,12); al((40,-58,18),(38,-23,5),24000,'#4f9fb8',46,6); al((74,-34,18),(56,-23,5),5200,'#b06a40',16,6); al((36,-23,1.3),(36,-23,-1),900,'#1fb8c8',30,10); haze((9,-23,3),'#a89050',.14)
    box(9,6,7,(-54,8,3.8),dirt('#1f4a3a','#0a1a14',.4,2,m=.4),bev=.5); box(9.4,6.4,.7,(-54,8.6,7.8),mat('#10241c',.4,.3),(.12,0,0),bev=.2); [ball(R(1,1.8),(-47+R(-2,2),10+R(-3,2),1.2),mat('#0c0e10',.25,coat=.5)) for _ in range(5)]; crate(-47,26,1,5,5,4,.3); crate(-4,-30,0,6,5,4,.2)
    cyl(1.6,.12,(6,-2,.05),STEEL(),n=30); tex('g3',11,7.6,(1,30.8,27),(pi/2,0,0),alpha=True,r=.7); tex('g1',12,5.6,(40,30.8,6),(pi/2,0,0),alpha=True,r=.8); tex('p1',5,7,(-7.6,30.8,14),(pi/2,0,.03),r=.6); tex('p2',5,7,(24.6,30.8,19),(pi/2,0,-.03),r=.6); papers(14,-55,55,-36,24,.05)
    [pipe([(q,30.4,34),(q,30.4,1)],.45,'#3a3f40') for q in (-10,25.5,56)]; cable([(-60,28,33),(-30,22,28),(0,29,32),(30,22,29),(60,29,33)]); al((0,-60,70),(0,0,0),90000,'#2f8ea8',70,exp=0)
    nav('ulica',-59,59,-38,30,(0,5),mur=((-5,1,22,30),(-50,-44,6,13))); ROOM.update(b=[-58,-38,58,28],rain=1); isocam(0,2,13,146,(2600,1700))
if __name__=='__main__': go('ulica',f,lambda:human('tomasz',{},(4,6,0),.4),exposure=.95)
