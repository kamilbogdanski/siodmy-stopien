"""Zamienia dane gry (siatki wnętrz, postacie, ruch) na pliki GLB i obrazy dla Godota."""
import json,struct,os,sys,numpy as np
from PIL import Image
S='/tmp/mh/';D='/tmp/gd/siodmy/zasoby/'
class G:
    def __init__(s): s.b=bytearray(); s.v=[]; s.a=[]
    def add(s,arr,typ,ct,mm=False,target=None):
        while len(s.b)%4: s.b.append(0)
        d=arr.tobytes(); v=dict(buffer=0,byteOffset=len(s.b),byteLength=len(d)); 
        if target: v['target']=target
        s.v.append(v); s.b+=d
        a=dict(bufferView=len(s.v)-1,componentType=ct,count=len(arr),type=typ)
        if mm: a['min']=np.atleast_1d(arr.min(0)).astype(float).tolist(); a['max']=np.atleast_1d(arr.max(0)).astype(float).tolist()
        s.a.append(a); return len(s.a)-1
    def save(s,js,f):
        while len(s.b)%4: s.b.append(0)
        js.update(asset=dict(version='2.0',generator='Siodmy stopien'),buffers=[dict(byteLength=len(s.b))],bufferViews=s.v,accessors=s.a)
        j=json.dumps(js,separators=(',',':'),ensure_ascii=False).encode(); j+=b' '*(-len(j)%4)
        o=struct.pack('<III',0x46546C67,2,28+len(j)+len(s.b))+struct.pack('<II',len(j),0x4E4F534A)+j+struct.pack('<II',len(s.b),0x004E4942)+bytes(s.b)
        open(f,'wb').write(o)
F32=5126
yup=lambda p:np.stack([p[...,0],p[...,2],-p[...,1]],-1)*.1
AZ=np.pi/4;EL=38*np.pi/180
RT=np.array([np.cos(AZ),np.sin(AZ),0]);V=np.array([np.sin(AZ)*np.cos(EL),-np.cos(AZ)*np.cos(EL),np.sin(EL)]);UP=np.cross(V,RT)
def pokoj(n):
    m=json.load(open(S+f'rooms/{n}.json'));b=open(S+f'rooms/{n}.bin','rb').read();nv,nf=m['nv'],m['nf']
    p=np.frombuffer(b,'<u2',nv*3).reshape(-1,3)/65535.;lo,hi=np.array(m['lo']),np.array(m['hi']);p=lo+p*(hi-lo)
    ix=np.frombuffer(b,'<u4' if nv>65535 else '<u2',nf,nv*6).astype('<u4').reshape(-1,3)
    P=p[ix].reshape(-1,3)              # osobne wierzchołki: ostre krawędzie
    q=P-np.array(m['c']);W=m['w'];H=W*m['res'][1]/m['res'][0];uv=np.stack([q@RT/W+.5,.5-q@UP/H],-1)
    T=P.reshape(-1,3,3);nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(nn,axis=1);ok=l>1e-7
    N=np.repeat(nn/np.maximum(l,1e-9)[:,None],3,0);k=np.repeat(ok,3);P,uv,N=P[k],uv[k],N[k]
    g=G();gp=yup(P).astype('<f4');gn=(yup(N)*10).astype('<f4')
    at=dict(POSITION=g.add(gp,'VEC3',F32,True,34962),NORMAL=g.add(gn,'VEC3',F32,False,34962),TEXCOORD_0=g.add(uv.astype('<f4'),'VEC2',F32,False,34962))
    g.save(dict(scene=0,scenes=[dict(nodes=[0])],nodes=[dict(name='Bryla',mesh=0)],meshes=[dict(name=n,primitives=[dict(attributes=at,material=0)])],materials=[dict(name='wnetrze',doubleSided=True)]),D+f'wnetrza/{n}.glb')
    na=m['nav'];y=lambda q:[round(q[0]*.1,4),round(q[2]*.1,4),round(-q[1]*.1,4)]
    L=sorted([[x,yy,z,h,min(e,9000)] for x,yy,z,h,e in m['lights']],key=lambda a:-a[4])[:8]
    json.dump(dict(srodek=y(m['c']),szer=W*.1,wys=H*.1,deszcz=bool(m.get('rain')),swiatla=[y(l[:3])+[l[3],l[4]] for l in L],poswiaty=[y([l[0],l[1],max(4,l[2]*.7)])+[l[3],l[4]] for l in m['lights'] if l[4]>1200][:9],siatka=dict(x=na['x'],y=na['y'],w=na['w'],h=na['h'],z=[round(z,2) for z in na['z']])),open(D+f'wnetrza/{n}.json','w'),separators=(',',':'))
    for s,o,q in(('','',94),('_alb','_kolor',88)):
        im=Image.open(S+f'rooms/{n}{s}.png').convert('RGB'); im=im.resize((im.width//2,im.height//2),3) if s else im; im.save(D+f'wnetrza/{n}{o}.webp',quality=q,method=4)
def qm(a,b): # xyzw
    x1,y1,z1,w1=np.moveaxis(a,-1,0);x2,y2,z2,w2=np.moveaxis(b,-1,0)
    return np.stack([w1*x2+x1*w2+y1*z2-z1*y2,w1*y2-x1*z2+y1*w2+z1*x2,w1*z2+x1*y2-y1*x2+z1*w2,w1*w2-x1*x2-y1*y2-z1*z2],-1)
def rot(q,v):
    u=q[:3];t=2*np.cross(u,v);return v+q[3]*t+np.cross(u,t)
QR=np.array([-np.sqrt(.5),0,0,np.sqrt(.5)]);A=json.load(open(S+'rooms/anim.json'))
nm=lambda a:a/np.linalg.norm(a,axis=-1,keepdims=True)
NAZ=dict(idle='stoi',walk='idzie',talk='mowi',sit='siedzi',push='pcha',torch='latarka',phone='telefon')
def postac(n):
    m=json.load(open(S+f'rooms/rx_{n}.json'));b=open(S+f'rooms/rx_{n}.bin','rb').read();nv,nf=m['nv'],m['nf'];o=0
    def rd(t,c,k):
        nonlocal o;a=np.frombuffer(b,t,c*k,o);o+=a.nbytes;return a.reshape(-1,k) if k>1 else a
    q=rd('<u2',nv,3);uv=rd('<u2',nv,2);ix=rd('<u2',nf,1);si=rd('u1',nv,4);sw=rd('u1',nv,4);no=rd('i1',nv,3);ao=rd('u1',nv,1)
    lo,hi=np.array(m['lo']),np.array(m['hi']);P=yup(lo+q/65535.*(hi-lo)).astype('<f4');N=nm(yup(no/127.)+1e-9).astype('<f4')
    w=sw.astype(float);w/=np.maximum(w.sum(1,keepdims=True),1);U=uv/65535.;U=np.stack([U[:,0],1-U[:,1]],-1) if FLIP else U
    g=G();at=dict(POSITION=g.add(P,'VEC3',F32,True,34962),NORMAL=g.add(N,'VEC3',F32,False,34962),TEXCOORD_0=g.add(U.astype('<f4'),'VEC2',F32,False,34962),
      JOINTS_0=g.add(si.copy(),'VEC4',5121,False,34962),WEIGHTS_0=g.add(w.astype('<f4'),'VEC4',F32,False,34962),COLOR_0=g.add(np.repeat(ao[:,None],4,1).copy(),'VEC4',5121,False,34962))
    g.a[at['COLOR_0']]['normalized']=True
    I=g.add(ix.astype('<u4'),'SCALAR',5125,False,34963)
    nb=len(A['bones']);loc=np.array(m['loc'],float);T=loc[:,:3]*.1;Q=nm(loc[:,3:]);T[0]=yup(loc[0,:3]);Q[0]=qm(QR,Q[0])
    gt=np.zeros((nb,3));gq=np.zeros((nb,4))
    for i,p in enumerate(m['par']):
        if p<0: gt[i],gq[i]=T[i],Q[i]
        else: gt[i]=gt[p]+rot(gq[p],T[i]);gq[i]=qm(gq[p],Q[i])
    IB=np.zeros((nb,4,4))
    for i in range(nb):
        c=gq[i]*[-1,-1,-1,1];R=np.stack([rot(c,e) for e in np.eye(3)],1);IB[i,:3,:3]=R;IB[i,:3,3]=-R@gt[i];IB[i,3,3]=1
    ib=g.add(IB.transpose(0,2,1).reshape(-1,16).astype('<f4'),'MAT4',F32)
    nodes=[dict(name='Szkielet',children=[2,1])]+[dict(name='Cialo',mesh=0,skin=0)]
    nodes+=[dict(name=A['bones'][i].replace('Bip01 ',''),translation=T[i].tolist(),rotation=Q[i].tolist()) for i in range(nb)]
    for i in range(nb):
        ch=[2+j for j in range(nb) if m['par'][j]==i]
        if ch: nodes[2+i]['children']=ch
    an=[]
    def klip(naz,t,qs,ps):
        ti=g.add(np.array(t,'<f4'),'SCALAR',F32,True);sm=[];cn=[]
        for i in range(nb):
            z=qs[:,i].copy()
            for k in range(1,len(z)):
                if z[k]@z[k-1]<0: z[k]*=-1
            sm.append(dict(input=ti,output=g.add(z.astype('<f4'),'VEC4',F32),interpolation='LINEAR'));cn.append(dict(sampler=len(sm)-1,target=dict(node=2+i,path='rotation')))
        sm.append(dict(input=ti,output=g.add(ps.astype('<f4'),'VEC3',F32),interpolation='LINEAR'));cn.append(dict(sampler=len(sm)-1,target=dict(node=2,path='translation')))
        an.append(dict(name=naz,samplers=sm,channels=cn))
    for k,c in A['clips'][m['g']].items():
        z=nm(np.frombuffer(bytes.fromhex(c['q']),'<i2').reshape(c['n'],nb,4)/32767.);z=z.copy();z[:,0]=qm(np.broadcast_to(QR,z[:,0].shape),z[:,0])
        p=np.array(c['p'],float);p[:,2]+=m['dz'].get(k,m['dz']['idle']);p=yup(p)*10
        if k=='idle': z0,p0=z[0],p[0]
        if c['n']==1: klip(NAZ[k],[0,.1],np.concatenate([z,z]),np.concatenate([p,p]))
        else: klip(NAZ[k],np.arange(c['n']+1)*c['d']/c['n'],np.concatenate([z,z[:1]]),np.concatenate([p,p[:1]]))
    for naz,k in(('spada',.85),('lezy',.75)):
        z=z0.copy();r=Q.copy();sg=np.where((z*r).sum(1)<0,-1,1)[:,None];y=nm(z+(r*sg-z)*k);y[0]=z[0];klip(naz,[0,.1],np.stack([y,y]),np.stack([p0,p0]))
    g.save(dict(scene=0,scenes=[dict(nodes=[0])],nodes=nodes,skins=[dict(inverseBindMatrices=ib,joints=list(range(2,2+nb)),skeleton=2)],
      meshes=[dict(name=n,primitives=[dict(attributes=at,indices=I,material=0)])],materials=[dict(name=n,doubleSided=True)],animations=an),D+f'postacie/{n}.glb')
    Image.open(S+f'rooms/rx_{n}_c.png').save(D+f'postacie/{n}_kolor.png');Image.open(S+f'rooms/rx_{n}_n.png').convert('RGB').save(D+f'postacie/{n}_faktura.png')
    return dict(plec=m['g'],lampa=m.get('lamp'),krok=A['clips'][m['g']]['walk']['s'],krok_t=A['clips'][m['g']]['walk']['d'])
FLIP=1
if __name__=='__main__':
    for n in 'biuro ulica bar schody m14 lab'.split(): pokoj(n)
    print({n:postac(n) for n in 'tomasz nadia marek lena bruno halski wera'.split()})
    for k in os.listdir(S+'clue'): Image.open(S+'clue/'+k).convert('RGB').resize((860,860),3).save(D+'dowody/'+k[:-4]+'.webp',quality=90)
    for n in 'tomasz nadia marek lena bruno halski wera'.split():
        im=Image.open(S+f'out/P2_{n}.png');im.thumbnail((900,1100),3);im.save(D+f'portrety/{n}.webp',quality=92,exact=True)
    for k in 'miasto tuby budka klatka ciemno kreda biuro'.split():
        Image.open(S+f'film/{k}.png').convert('RGB').resize((1920,1080),3).save(D+f'film/{k}.webp',quality=91)
        if k!='ciemno': Image.open(S+f'film/{k}_z.png').convert('L').resize((960,540),3).save(D+f'film/{k}_z.webp',quality=90)
    for k in('t_cien','t_swiatlo'): Image.open(S+f'film/{k}.png').resize((1920,1080),3).save(D+f'film/{k}.webp',quality=92,exact=True)
    A_=json.load
    for n,k in dict(biuro=(.2,.15),ulica=(.25,.0),bar=(.15,.1),schody=(.1,.1),m14=(.15,.1),lab=(.2,.1)).items():
        im=Image.open(S+f'rooms/{n}.png').convert('RGB');W,H=im.size;im.crop((int(W*k[0]),int(H*k[1]),int(W*(k[0]+.62)),int(H*k[1]+W*.62*9/16))).resize((640,360),3).save(D+f'wnetrza/{n}_mapa.webp',quality=88)
