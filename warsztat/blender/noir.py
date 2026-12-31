# strój detektywa z lat 50.: trencz (postawiony kołnierz, pagony, klapa na piersi, pasek) i fedora z wgniecioną główką
from hum import *
from mathutils.bvhtree import BVHTree
TRENCH='#74695a'
gs=lambda x,c,w:math.exp(-((x-c)/w)**2)
def grid(P,nu,nv,b=None,q=None):
    P=np.array(P); Q=np.zeros((len(P),len(BONES)))
    if q is not None: Q=np.array(q)
    else:
        for k,w in b.items(): Q[:,BI[k]]=w
    F=[[j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i] for j in range(nv-1) for i in range(nu-1)]; return P,Q,F,F,np.array([(i/nu,j/nv) for j in range(nv) for i in range(nu)])
def hat(s,col='#4b443c',band='#17130f'):
    v=s.v[:NB]; hy=s.v[J['head____head']].mean(0)[1]; hd=v[(W[:NB,BI['head']]>.5)&(v[:,1]>hy)]; top=hd[:,1].max(); y0=top-.80; r=hd[np.abs(hd[:,1]-y0)<.14]
    c=np.array([0,0,(r[:,2].max()+r[:,2].min())/2]); rx=(r[:,0].max()-r[:,0].min())/2+.10; rz=(r[:,2].max()-r[:,2].min())/2+.10; n=73; A_=[-math.pi/2+2*math.pi*i/(n-1) for i in range(n)]
    def side(a,t):
        f=math.sin(a); H=.95+.13*f; p=sum(gs(a,math.pi/2+d,.40) for d in(-.80,.80))*t**1.3*.30; k=(1-.15*t-.07*t**5)*(1-p); return np.array([c[0]+rx*k*math.cos(a),y0+H*t,c[2]+rz*k*math.sin(a)-.04*t])
    Cr=[side(a,t) for t in np.linspace(0,1,12) for a in A_]
    for q in(.94,.82,.66,.48,.3,.12,.01):
        for a in A_:
            e=side(a,1); m=np.array([c[0],0,c[2]-.04]); x=m[0]+(e[0]-m[0])*q; z=m[2]+(e[2]-m[2])*q; u=(1-q); y=e[1]*q+(y0+.95)*(1-q)+.07*math.sin(min(1,u*3)*math.pi/2)-.36*gs(x,0,.30)*min(1,u*3.2)*(1-.25*(z-m[2])/rz); Cr.append([x,y,z])
    B=[]; br=11
    for j in range(br):
        t=j/(br-1)
        for a in A_:
            f=max(0,math.sin(a)); b=max(0,-math.sin(a)); sd=abs(math.cos(a)); k=1+t*(.40+.10*f-.03*b); B.append([c[0]+rx*k*math.cos(a),y0+.03-.17*t**1.3*f*f+.16*t**2.2*sd**3+.20*t*t*b-.03*math.sin(t*math.pi),c[2]+rz*k*math.sin(a)])
    bd=[]; 
    for t,o in((.0,1.02),(.01,1.065),(.245,1.055),(.255,1.01)):
        for a in A_: p=side(a,t); p[0]=c[0]+(p[0]-c[0])*o; p[2]=c[2]+(p[2]-c[2])*o; bd.append(p)
    bow=[[c[0]+rx*1.10,y0+dy,c[2]-.05+dz] for dy in(.02,.13,.24) for dz in(-.20,-.12,0,.12,.20)]; bow=[[x+(.045 if abs(z-c[2]+.05)>.1 else .0),y,z] for x,y,z in bow]
    # lekko nasunięta na czoło i przechylona
    R=np.array(Euler((math.radians(2.5),0,math.radians(-4)),'XYZ').to_matrix()); o=np.array([0,y0,c[2]]); tr=lambda P:(np.array(P)-o)@R.T+o+np.array([0,.02,.0])
    for p in s.parts:                                                   # włosy schowane pod kapeluszem
        if p[0].startswith('short'):
            q=p[1]; k=np.clip((q[:,1]-(y0-.12))/.14,0,1); d=np.sqrt((q[:,0]/rx)**2+((q[:,2]-c[2])/rz)**2); g=np.where(d>.72,.72/np.maximum(d,1e-6),1); g=1+(g-1)*k; q[:,0]*=g; q[:,2]=c[2]+(q[:,2]-c[2])*g; q[:,1]=np.minimum(q[:,1],y0+.35)
    fm=pmat('felt',tint=col,r=.95,sheen=.35,noise=900,wr=.25); bm=pmat('band',tint=band,r=.8,sheen=.2)
    for nm,P,nv,m in(('hat',Cr,19,fm),('hat',B,br,fm),('hatband',bd,4,bm)): s.parts.append([nm,*grid(tr(P),n,nv,{'head':1}),m,1])
def noir(s):
    hat(s)
    out=next(p for p in s.parts if p[0].startswith('toigo_male')); P=out[1]; T=BVHTree.FromPolygons(P.tolist(),[list(f) for f in out[3]]); Bt=BVHTree.FromPolygons(s.v[:NB].tolist(),FV[[k for k,f in enumerate(FV) if max(f)<NB]].tolist())
    cm=s.cm; nk=s.v[J['neck01____head']].mean(0)
    def down(x,z,d=0.):
        h=T.ray_cast(Vector((x,nk[1]+1.6,z)),Vector((0,-1,0))); return h[0].y if h[0] else d
    def front(x,y):
        h=T.ray_cast(Vector((x,y,6)),Vector((0,0,-1))); return h[0].z if h[0] else 0
    # kołnierz: siedzi na barkach, z tyłu stoi, z przodu wywija się i opada na klapy
    n=49; K=9; C=[]; Q=[]
    for j in range(K):
        t=j/(K-1)
        for i in range(n):
            u=i/(n-1)*2-1; a=-math.pi/2+u*math.pi*.90; f=max(0,math.sin(a)); sd=abs(math.cos(a)); rr=.86+.05*f; x=nk[0]+rr*1.02*math.cos(a); z=nk[2]+.10+rr*.96*math.sin(a); yb=down(x,z,nk[1]-.3)
            yb=min(yb,nk[1]+.25)-.05; hgt=.66-.16*f; lean=.02*t+.13*t**2+.34*f*t*t; tip=max(0,abs(u)-.72)/.28
            C.append([x+math.cos(a)*lean*(1+.5*tip),yb+hgt*t*(1-.10*tip)-.10*t*t*f,z+math.sin(a)*lean*.8+.10*tip*t+.012*math.sin(a*9)*t]); q=np.zeros(len(BONES)); q[BI['spine01']]=.75; q[BI['neck01']]=.25; Q.append(q)
    s.parts.append(['collar',*grid(C,n,K,q=Q),cm,1])
    bt=pmat('guzik',tint='#2c2018',r=.3,coat=.4)
    def disc(p,nrm,r=.075):
        nrm=np.array(nrm,float); nrm/=np.linalg.norm(nrm); t=np.cross(nrm,[.3,1,.2]); t/=np.linalg.norm(t); b=np.cross(nrm,t); D=[]
        for rr,h in((r,0),(r,.03),(r*.72,.035),(.001,.02)):
            for i in range(13): a=2*math.pi*i/12; D.append(np.array(p)+nrm*h+rr*(math.cos(a)*t+math.sin(a)*b))
        return D
    for sg in(1,-1):
        # pagon
        E=[]; e=s.v[J[f"upperarm01.{'L' if sg>0 else 'R'}____head"]].mean(0); ws=(-.30,-.27,-.1,.1,.27,.30)
        for t in np.linspace(0,1,9):
            x=(.98+(abs(e[0])+.12-.98)*t)*sg; k=.62+.38*min(1,t*1.4)
            for w in ws: z=e[2]-.02+w*k*.85; E.append([x,down(x,z,e[1])+.075-(.07 if abs(w)==.30 else 0),z])
        b={'spine01':.55,'shoulder01.'+('L' if sg>0 else 'R'):.45}; s.parts.append(['pagon',*grid(E,6,9,b),cm,1])
    return s
