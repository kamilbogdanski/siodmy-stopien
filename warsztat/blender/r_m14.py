from iso import *
from r_ulica import ntext
def karbowany(P,r,m,skok=.42,wys=.16,n=20):
    """gumowy wąż karbowany: przekrój prowadzony po krzywej Catmulla-Roma, pierścienie co `skok`"""
    V=[Vector(p) for p in P]; V=[V[0]*2-V[1]]+V+[V[-1]*2-V[-2]]; L=[]
    for i in range(1,len(V)-2):
        for j in range(60):
            t=j/60; a,b,c,d=V[i-1:i+3]; L.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    L.append(V[-2]); D=[0.]
    for p,q in zip(L,L[1:]): D.append(D[-1]+(q-p).length)
    K=int(D[-1]/skok*8); O=[]; k=0
    for i in range(K+1):
        s_=D[-1]*i/K
        while k<len(D)-2 and D[k+1]<s_: k+=1
        O.append(L[k].lerp(L[k+1],(s_-D[k])/max(D[k+1]-D[k],1e-6)))
    T=[(O[min(i+1,K)]-O[max(i-1,0)]).normalized() for i in range(K+1)]; N=T[0].orthogonal().normalized(); v=[];f_=[]
    for i,(p,t) in enumerate(zip(O,T)):
        N=(N-t*N.dot(t)).normalized(); B=t.cross(N); q=r*(1-wys*(.5-.5*cos(2*pi*i/8))**1.5)
        v+=[tuple(p+(N*cos(2*pi*j/n)+B*sin(2*pi*j/n))*q) for j in range(n)]
    f_=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(K) for j in range(n)]
    return mesh(v,f_,m),O,T
def waz_marka():
    """zasilanie Marka: gniazdo w stacji, wąż opada na podłogę, zwija się i wraca w górę do złącza na jego plecach"""
    st=STEEL(); g=mat('#1a1d20',.42,bump=.05,scale=20,rvar=.15,coat=.25)
    box(3.2,.5,3.6,(8.4,26.6,5.4),mat('#20262a',.35,.7),bev=.18); [nx(ball(.13,(8.4+a,26.3,5.4+b),st)) for a in(-1.25,1.25) for b in(-1.45,1.45)]; nx(ball(.16,(9.5,26.2,7.9),emat('#3ab8ff',40)))
    P=[(8.4,26.1,5.4),(8.5,24.9,5.2),(9.4,23.4,2.6),(11.4,21.2,.75),(13.2,18.2,.62),(11.6,15.9,.62),(9.0,17.2,.62),(8.9,20.4,.95),(8.2,22.9,4.2),(6.6,23.9,9.2),(4.9,23.4,12.6),(4.2,22.3,13.2)]
    o,O,T=karbowany(P,.56,g); nx(o)
    for i,h,r in((0,1.1,.82),(3,.5,.95),(len(O)-1,1.2,.8)):
        c=cyl(r,h,tuple(O[i]),st,n=32); c.rotation_euler=T[i].to_track_quat('Z','Y').to_euler(); nx(c)
    for k,(c,d) in enumerate((('#3a1210',.5),('#0c1a2a',.62))): nx(tube([tuple(Vector(p)+Vector((d*cos(i*1.3+k*2),d*sin(i*1.3+k*2)*.6,.25+.2*sin(i*1.7+k)))) for i,p in enumerate(P)],.13,mat(c,.45,coat=.3)))
    for i in(int(len(O)*.2),int(len(O)*.82)):
        c=cyl(.78,.3,tuple(O[i]),mat('#0c0d0e',.5),n=24); c.rotation_euler=T[i].to_track_quat('Z','Y').to_euler(); nx(c)
def f():
    start(); fl=dirt('#7a4a28','#2c180c',.3,1.2,coat=.3); [box(3.6,58,1.6,(-37+i*3.7,0,-.8),fl,bev=.06) for i in range(21)]; box(80,58,1,(0,0,-1.5),mat('#0a0b0c',.8)); box(26,24,.2,(26,-16.8,.05),tiles('#7a9a8c','#d0cbb4',2.6,.2,.04,.6),bev=0)
    W=imat('n_wall',.85); 
    for n in W.node_tree.nodes:
        if n.type=='TEX_IMAGE': n.extension='REPEAT'
    w1=dirt('#6a4636','#33201a',.75,1.2); wall('x',-40,40,29,30,w1,baseh=9,base='#24160e',holes=((14,28,10,24),)); wall('y',-29,29,-40,30,w1,baseh=9,base='#24160e',holes=((-26,-14,0,22),)); box(82,1.6,3,(0,-29.8,-1.4),mat('#0a0d0e',.5)); box(1.6,60,3,(40.8,0,-1.4),mat('#0a0d0e',.5))
    def paper(x0,x1,y0,y1,rot):
        for a in np.arange(x0,x1-.1,5):
            for z in np.arange(9,29.9,5):
                h=min(5,30-z); L=(a+2.5,28.95,z+h/2) if rot==0 else (-39.95,a+2.5,z+h/2); g=nx(grid(5,h,W,nx=1,ny=1,loc=L,rot=(pi/2,0,0 if rot==0 else pi/2)))
    paper(-40,14,0,0,0); paper(28,40,0,0,0); paper(-14,29,0,0,1); 
    # okno: magenta z zewnątrz
    box(14,.3,14,(21,31,17),emat('#c02a78',1.5),bev=0); [box(.6,1,14,(x,29.4,17),mat('#2a1c12')) for x in (14.2,21,27.8)]; box(16,2.4,.8,(21,28.6,9.6),WOOD(),bev=.15); [nx(grid(4.4,17,mat('#8a2a3a',.9,trans=.2),lambda x,y,u,t:(x,y,.35*sin(x*5)),40,4,(x,28,17.4),(pi/2,0,0))) for x in (12.4,29.6)]; al((21,34,26),(14,6,0),42000,'#ff3a98',12,12); haze((20,26,16),'#a02060',.36)
    [rek('roslina',x,28,a,h=5.4,z=10,ciemniej=.6) for x,a in ((17,.4),(24.4,2))]
    # stół z lampą nad blatem
    d=dirt('#6a3a1c','#2c160a',.22,2,coat=.6); dywan('n_d_m14',29,29,-6,4,0,okragly=True); cyl(7.4,.7,(-6,4,7.6),d,bev=.2,n=64); lathe([(3.4,0),(1.2,1),(.9,5),(2,7.4)],d,(-6,4,0),n=24); [krz(-6+9*cos(a),4+9*sin(a),a-pi/2) for a in (.4,2.4,-2)]
    lathe([(.4,3),(2.6,1.6),(4.4,0),(4.2,0),(2.4,1.5),(.3,2.8)],mat('#c08a3a',.6,trans=.3),(-6,4,19),n=40); nx(ball(1,(-6,4,19.4),emat('#ffd28a',40))); nx(tube([(-6,4,22),(-6,4,33)],.09,mat('#0a0a0a'))); pl((-6,4,17.6),'#ffb860',5200,1.4); haze((-6,4,14),'#c88030',.3); [lathe([(0,.15),(.6,0),(.8,1.1),(.7,1.1),(.5,.2)],mat('#e8dcc8',.15,coat=1),(-6+x,4+y,8),n=20) for x,y in ((-3,1.6),(3,-2))]; box(3.4,2.2,1,(-6.6,5.6,8.4),mat('#1c1e20',.3),bev=.2)
    # ściana ze zdjęciami i kredens
    box(20,6,10,(-24,25.6,5),d,bev=.3); box(18,4,9,(-24,26.6,15),mat('#4a2814',.25,coat=.6),bev=.2); nx(box(16.6,.2,7.6,(-24,24.5,15),mat('#a8c8c0',.03,trans=.9),bev=0)); neon([(-32,25.4,19),(-16,25.4,19)],'#ffca80',7,.1); [lathe([(1,0),(1.1,1.2),(1,1.2)],mat(random.choice(['#d8cfb8','#7a9aa0','#c0a070']),.2,coat=1),(-31+i*1.8,26,10.2+4.2*(i%2)),n=14) for i in range(9)]
    for i,(y,z,w,h) in enumerate(((-8,20,4,5),(-2,21,5,4),(4,19.6,4,5.4),(10,21,5,4),(-5,14.6,3.4,3.4),(7,14.4,4,3.2),(16,19,6,7.6))): box(.4,w,h,(-39.6,y,z),BRASS(),bev=.1); nx(box(.1,w-.9,h-.9,(-39.34,y,z),mat('#b8ac94',.8),bev=0)); tex(('f_sama','f_jezioro','f_sama','f_razem','f_jezioro','f_razem','f_sama')[i],w-1.3,h-1.3,(-39.25,y,z),(pi/2,0,pi/2),r=.12,coat=1)
    al((-35,4,25),(-40,4,17),900,'#ffcf8a',2,24); rek('fotel2',-34.4,4,pi/2,w=24,ciemniej=1); 
    # magnetofon na stoliku
    box(5,7,5,(-35,20,2.5),d,bev=.2); rek('magnetofon',-35,20,pi/2,w=5.6,z=5); nx(ball(.14,(-32.6,22,5.8),emat('#ff3030',30)))
    # wnęka Marka: stacja dokująca, niebieskie światło
    box(2,13,24,(-39,-6-6.9,12) if 0 else (4,28.2,12),mat('#12181c',.35,.6),bev=.4) if 0 else None
    box(13,2.4,25,(4,28,12.5),mat('#12181c',.35,.6),bev=.5); neon([(-1.4,26.6,1),(-1.4,26.6,24),(9.4,26.6,24),(9.4,26.6,1)],'#3ab8ff',20,.2); [nx(box(8,.2,.35,(4,26.7,4+i*3),emat('#3ab8ff',2.4),bev=0)) for i in range(6)]; al((4,25,14),(4,0,0),6500,'#2aa8ff',10,20); haze((4,24,12),'#1878c0',.36); waz_marka()
    # kuchnia
    c=dirt('#8a9a84','#3a463a',.35,2,coat=.3); box(6,24,9,(36.4,-14,4.5),c,bev=.2); box(6.6,24.6,.8,(36.2,-14,9.4),mat('#b8b4a4',.2,bump=.1,coat=.5),bev=.15); box(4,5,1,(36,-9,9.6),STEEL(),bev=.3); [cyl(1.5,.2,(36+a*1.4,-19+b*1.7,9.95),mat('#0a0a0a',.4),n=24) for a in(-1,1) for b in(-1,1)]; lathe([(1.5,0),(1.8,.9),(1.2,2.2),(.3,2.6)],mat('#b03a2a',.2,coat=1),(34.6,-17.3,10),n=24); nx(tube([(37.4,-20.7,10.1)]+[(37.4+.9*cos(a),-20.7+.9*sin(a),10.1) for a in np.linspace(0,6.3,14)],.12,emat('#3a8aff',9))); pl((35,-19,14),'#5aa8ff',500,1); rek('lodowka',36.4,2,-pi/2,h=17,ciemniej=.7); rek('radio',36.6,-24,-pi/2,w=4.6,z=9.85,ciemniej=.8)
    # łóżko/tapczan, maszyna do szycia, szafa, drzwi
    rek('lozko',29,20,-pi/2,d=18,ciemniej=.75)
    box(9,5.4,.7,(-22,-22,7),d,bev=.15); [box(.5,.5,7,(-22+a*3.8,-22+b*2,3.5),mat('#15181a',.4,.6)) for a in(-1,1) for b in(-1,1)]; box(5,1.6,1,(-22,-22,7.8),mat('#0c0c10',.15,coat=1),bev=.2); box(1.2,1.4,3.4,(-20,-22,9.6),mat('#0c0c10',.15,coat=1),bev=.4); box(5,1.2,1,(-22,-22,11.2),mat('#0c0c10',.15,coat=1),bev=.4); nx(grid(5,4,mat('#7a1c2a',.9),lambda x,y,u,t:(x,y,.4*fb(x,y)),14,10,(-24,-22.6,7.7)))
    box(.5,12.4,22,(-40.6,-20,11),dirt('#3a2416','#160c06',.4,2),bev=.1); nx(tube([(-39.8,-26.2,0),(-39.8,-26.2,22.3),(-39.8,-13.8,22.3),(-39.8,-13.8,0)],.5,mat('#20140c',.5),res=1)); al((-37,-20,20),(-28,-19,0),1400,'#ffb060',4,8)
    cyl(1.8,.4,(-34,-10.4,.2),WOOD(),n=20); cyl(.22,16,(-34,-10.4,8),WOOD(),n=12); lathe([(2.9,0),(1.6,.35),(1.5,1.2),(1.1,2),(0,1.7)],mat('#3a3a40',.8,sheen=.4),(-34,-10.4,15.8),n=30)
    papers(6,-14,18,-24,-8); rek('walizka',10,-24.6,.3,w=7,ciemniej=.6); rek('ksiazki',10,-24.4,.5,w=4.6,z=1.6); gniazdko(-10,29,2.6); gniazdko(-40,-11,11,'y',True); lathe([(1.4,0),(1.9,2),(1.6,2.1)],STEEL(),(16,-12,0),n=24); al((0,-60,60),(0,0,0),22000,'#4a7a98',60,exp=0); al((30,-24,26),(28,-14,0),2600,'#9ad8c0',8)
    nav('m14',-39,39,-28,28,(-20,-10)); ROOM.update(b=[-38,-27,38,27]); isocam(0,1,10,108,(2300,1550))
if __name__=='__main__': go('m14',f,lambda:(human('nadia',{},(-2,-8,0),.6),human('marek',{},(4,22,0),0)),exposure=.85)
