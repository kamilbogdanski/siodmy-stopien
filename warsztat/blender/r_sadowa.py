from iso import *
def cover(w,d,h,x,y,r=0,seed=0,c='#a8a69a'):
    """mebel pod prześcieradłem"""
    m=mat(c,.95,bump=.15,scale=6,var=.25)
    def fn(a,b,u,t):
        X,Y=a*1.0,b*1.0; e=max(abs(X)-w/2,abs(Y)-d/2,0); z=h*(1-min(1,e/1.7)**.8)+.35*fb(a*.35+seed,b*.35)*(1 if e<.1 else 1.7); k=1-.55*min(1,e/6); s=1+.0*e
        px=max(-w/2,min(w/2,X))+(X-max(-w/2,min(w/2,X)))*.32*(1+.35*sin(b*1.9+seed)); py=max(-d/2,min(d/2,Y))+(Y-max(-d/2,min(d/2,Y)))*.32*(1+.35*sin(a*1.9+seed)); return (px,py,max(.05,z))
    return grid(w+8,d+8,m,fn,64,64,(x,y,0),(0,0,r))
def f():
    start(); fl=dirt('#5a4636','#221812',.45,1.3); [box(3.6,54,1.6,(-33+i*3.7,0,-.8),fl,bev=.06) for i in range(19)]; box(72,54,1,(0,0,-1.5),mat('#0a0b0c',.8)); W=dirt('#50606a','#222b32',.8,1.1); wall('x',-35,35,27,28,W,baseh=3,base='#3a4248',holes=((-8,8,9,24),)); wall('y',-27,27,-35,28,W,baseh=3,base='#3a4248',holes=((-24,-13,0,21.5),)); box(72,1.6,3,(0,-27.8,-1.4),mat('#0a0d0e',.5)); box(1.6,56,3,(35.8,0,-1.4),mat('#0a0d0e',.5))
    # okno, latarnia z ulicy
    box(16,.3,15,(0,30,16.5),emat('#24608a',1.6),bev=0); [box(R(2,4),.4,R(4,9),(-7+i*3.4,29.6,10+R(0,3)),mat('#04080c',.9),bev=0) for i in range(5)]; [box(.6,1.2,15,(x,27.2,16.5),mat('#c8c4b4',.6)) for x in (-7.8,0,7.8)]; box(16,1,.5,(0,27.2,18),mat('#c8c4b4',.6)); box(18,2.6,.7,(0,26,8.8),mat('#b8b4a4',.6),bev=.1); [nx(grid(4,16.4,mat('#8a98a0',.9,trans=.35),lambda x,y,u,t:(x,y,.3*sin(x*5)),36,4,(x,25.8,16.8),(pi/2,0,0))) for x in (-8.6,8.6)]; al((0,34,30),(-2,4,0),64000,'#5aa8f0',14,14); haze((0,24,16),'#2a6aa0',.36); haze((-2,10,3),'#1c4a70',.18)
    d=dirt('#5e3a20','#28160a',.35,2,coat=.3)
    # stół w kuchni, dwa krzesła, herbata; goła żarówka
    cyl(6,.6,(-14,-1,7.4),d,bev=.2,n=56); lathe([(2.8,0),(1,1),(.8,5),(1.6,7.2)],d,(-14,-1,0),n=24); krz(-14,7.6,0); krz(-22.4,-3,pi/2+.2); [lathe([(.9,0),(1,1.5),(.85,1.5),(.8,.3)],mat(c,.25,coat=.8),(x,y,7.8),n=20) for x,y,c in ((-12,.4,'#c8c0ac'),(-16.4,-2,'#a83a34'))]; lathe([(1,0),(1.1,1.4),(.6,1.5)],mat('#b8c0c0',.1,trans=.7),(-14,-2.6,7.8),n=16)
    nx(tube([(-14,-1,26),(-14,-1,34)],.08,mat('#0a0a0a'))); nx(ball(.75,(-14,-1,25.2),emat('#ffd49a',44),(1,1,1.3))); pl((-14,-1,23.6),'#ffc080',6200,.8); haze((-14,-1,22),'#a86c30',.26)
    # kuchenka i zlew
    c=dirt('#8a9088','#3a403a',.35,2,coat=.3); box(18,6,9,(-23.5,23.6,4.5),c,bev=.2); box(18.6,6.6,.8,(-23.5,23.4,9.4),mat('#a8a698',.25,bump=.1,coat=.4),bev=.15); box(5,4,1,(-19,23.4,9.6),STEEL(),bev=.3); lathe([(1.5,0),(1.8,.9),(1.2,2.2),(.3,2.6)],mat('#8a9aa0',.2,.6),(-28,23.4,9.8),n=24); box(17,4,7,(-23.5,25,20),c,bev=.2); [box(5.2,.2,6,(-29+i*5.5,22.9,20),dirt('#98a098','#4a504a',.35,2,coat=.3),bev=.12) for i in range(3)]; [lathe([(.8,0),(.9,2),(.7,2.2)],mat(k,.4),(-25+i*2,24.6,9.8),n=16) for i,k in enumerate(('#c8b070','#7a3a2a'))]
    # biurko Wolskiego z maszyną do pisania
    box(16,7.4,.8,(22,21,8),d,bev=.2); [box(4.4,6.6,7.6,(22+q*5.6,21,3.8),d,bev=.2) for q in (-1,1)]; [box(3.6,.2,2,(22+q*5.6,17.6,1.7+k*2.4),dirt('#4a2c16','#1e1008',.3,2),bev=.1) for q in (-1,1) for k in range(3)]; rek('maszyna',21,21,0,w=5.2,z=8.4,eksport=False); nx(grid(3.4,3.6,mat('#dcd4bc',.8),loc=(21,22.5,12.3),rot=(1.25,0,0),nx=2,ny=2)); nx(box(3.4,4.6,.5,(26.6,20.4,8.7),mat('#5a1c1c',.6),(0,0,.2),bev=.1)); krz(21,12.6,pi); lathe([(1.5,0),(1.3,.4),(.3,.6),(.25,4.6),(1.9,4.8),(.9,6.4)],mat('#2a4a3a',.3,.4),(28,22.6,8.4),n=24); pl((27.4,21,12.6),'#ffc888',900,.8)
    tex('board2',12,8,(22,26.9,19.5),(pi/2,0,0),r=.85); box(12.8,.3,8.8,(22,27.1,19.5),mat('#2a1a10',.5),bev=.1)
    # kącik Lenki: łóżko, rysunek, czerwony rower
    rek('lozko',24,-20,-pi/2,d=18,ciemniej=.8); ball(1,(27,-18.6,5.8),mat('#7a5434',.95,bump=.6,scale=20)); ball(.75,(27,-18.6,7.1),mat('#7a5434',.95,bump=.6,scale=20)); [ball(.28,(27+q*.55,-18.6,7.8),mat('#7a5434',.95)) for q in (-1,1)]
    r=mat('#b01c20',.25,.3,coat=1); b=(29,3); rek('rower',29,3,.25,d=14,barwa=(.95,.07,.06)); box(2.4,9,5.4,(29,3,2.7),mat('#000000',.9)) if 0 else None
    # meble pod prześcieradłami, lustro, walizka
    cover(11,6.4,6.4,2,-19,.15,3); cover(5.6,5.6,9,8,16.4,.2,9); cover(1.4,6.4,16,-31.6,3,0,5); 
    rek('walizka',-28,-9.4,.15,w=8.4,ciemniej=.6); rek('ksiazki',-28.4,-9.2,.5,w=4.4,z=1.9)
    rek('kaloryfer',0,25.9,0,w=12,z=.6,ciemniej=.6); rek('zegar',-12.6,26.6,0,h=4,z=19,ciemniej=.8,eksport=False); gniazdko(12,27,2.6); gniazdko(-35,-11.4,11,'y',True) if 0 else None
    # drzwi z miarką wzrostu, rysunki
    box(.5,11.4,21.5,(-35.6,-18.5,10.8),dirt('#6a665a','#34322c',.5,2),bev=.1); nx(tube([(-34.8,-24.2,0),(-34.8,-24.2,21.8),(-34.8,-12.8,21.8),(-34.8,-12.8,0)],.5,mat('#8a8678',.5),res=1)); tex('miarka',4.4,13.2,(-34.9,-9.6,9.6),(pi/2,0,pi/2),alpha=True,r=.8); al((-31,-18,20),(-22,-16,0),1100,'#ffb870',3,6)
    tex('rysunek',5.4,4,(17,26.9,12.6) if 0 else (-34.85,10,17),(pi/2,0,pi/2),r=.8); tex('rysunek',4.6,3.4,(-34.85,16,15.6),(pi/2,.08,pi/2),r=.8); dywan('n_d_sadowa',24,15,20,2,.05,fredzle='#c8c0ac'); papers(8,-24,24,-20,16); crate(-30,-24,0,6,5,5,.1) if 0 else None; al((0,-56,56),(0,0,0),15000,'#4a7a98',56,exp=0); al((24,-22,24),(24,-14,0),1500,'#8ab8d8',8)
    nav('sadowa',-34,34,-26,26,(-20,-12),mur=((27,31,-4,10),)); ROOM.update(b=[-33,-25,33,25]); isocam(0,1,9.5,98,(2200,1500))
if __name__=='__main__': go('sadowa',f,None,exposure=.95)
