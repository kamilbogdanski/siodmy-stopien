"""Wstawia wnętrze po nowym renderze razem z bryłą i siatką chodzenia: python3 wnetrze_wstaw.py m14
Potem w Godocie scena z samym skryptem wnetrze_zasoby.gd (godot --headless ... -- m14 bar; zapisuje bryla.res, kolizja.res i siatka.res z /tmp/pk)."""
import json,math,numpy as np,os,shutil,sys
from PIL import Image
n=sys.argv[1];K=os.path.abspath(__file__).rsplit('/warsztat/',1)[0]+'/';R='/tmp/mh/rooms/';G=K+f'scenografia/{n}/';W=K+f'przegladarka/scenografia/{n}/'
KADR=dict(komisariat=(.15,.12),sadowa=(.15,.12),willa=(.12,.08),cmentarz=(.3,.05),biuro=(.2,.15),ulica=(.25,.0),bar=(.15,.1),schody=(.1,.1),m14=(.15,.1),lab=(.2,.1))
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
im=Image.open(R+n+'.png').convert('RGB');w,h=im.size;print(w,h);im.save(G+'tlo.webp',quality=95,method=4)
al=Image.open(R+n+'_alb.png').convert('RGB');al.resize((w//2,h//2),3).save(G+'kolor.webp',quality=88,method=4)
I=np.load(R+n+'_hdr.npz')['i'].astype(np.float32).max(2);s=lin(np.asarray(im,np.float32)/255).max(2);r=I/np.maximum(s,.05);med=np.median(r[(s>.1)&(s<.4)])
e=np.clip(np.log2(np.maximum(r/med,1e-3)),0,4)/4*np.clip((I/med-.55)/.6,0,1);Image.fromarray((e*255).astype(np.uint8)).resize((w//2,h//2),4).save(G+'energia.webp',quality=90,method=4)
nn=np.load(R+n+'_norm.npz')['n'].astype(np.float32);nn=np.stack([nn[...,0],nn[...,2],-nn[...,1]],-1);Image.fromarray(((np.clip(nn,-1,1)*.5+.5)*255).astype(np.uint8)).resize((w//2,h//2),4).save(G+'normalne.webp',quality=88,method=4)
k=KADR[n];m=im.crop((int(w*k[0]),int(h*k[1]),int(w*(k[0]+.62)),int(h*k[1]+w*.62*9/16))).resize((640,360),3);m.save(G+'mapa.webp',quality=88);q=Image.open(W+'miniatura.webp').size;(m if q==(640,360) else im.resize(q,1)).save(W+'miniatura.webp',quality=88)
o=Image.open(W+'tlo.webp').size;assert abs(w/h-o[0]/o[1])<.002;im.resize(o,1).save(W+'tlo.webp',quality=86,method=6);al.resize((o[0]//2,o[1]//2),1).save(W+'albedo.webp',quality=80,method=6)
d=json.load(open(R+n+'.json'));old=json.load(open(W+'siatka.json'));d.pop('lights',0);print(sorted(d),sorted(old));json.dump({k:d.get(k,old[k]) for k in old},open(W+'siatka.json','w'),separators=(',',':'));shutil.copy(R+n+'.bin',W+'bryla.bin')
# surowe dane dla Godota
b=open(R+n+'.bin','rb').read();nv,nf=d['nv'],d['nf'];p=np.frombuffer(b,'<u2',nv*3).reshape(-1,3)/65535.;lo,hi=np.array(d['lo']),np.array(d['hi']);p=lo+p*(hi-lo);ix=np.frombuffer(b,'<u4' if nv>65535 else '<u2',nf,nv*6 if nv<=65535 or 1 else 0).reshape(-1,3)
A,E=math.radians(45),math.radians(38);RT=np.array([math.cos(A),math.sin(A),0]);V=np.array([math.sin(A)*math.cos(E),-math.cos(A)*math.cos(E),math.sin(E)]);UP=np.cross(V,RT)
Q=p[ix].reshape(-1,3);q=Q-np.array(d['c']);ww=d['w'];H=ww*d['res'][1]/d['res'][0];uv=np.stack([q@RT/ww+.5,.5-q@UP/H],-1);T=Q.reshape(-1,3,3);N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(N,axis=1);ok=l>1e-7;N=np.repeat(N/np.maximum(l,1e-9)[:,None],3,0);kk=np.repeat(ok,3);Q,uv,N=Q[kk],uv[kk],N[kk]
yup=lambda v:np.stack([v[:,0],v[:,2],-v[:,1]],-1)*.1
os.makedirs('/tmp/pk',exist_ok=True);open(f'/tmp/pk/{n}.raw','wb').write(np.array([len(Q)],'<u4').tobytes()+yup(Q).astype('<f4').tobytes()+(yup(N)*10).astype('<f4').tobytes()+uv.astype('<f4').tobytes())
na=d['nav'];json.dump(dict(siatka=dict(x=na['x'],y=na['y'],w=na['w'],h=na['h'],z=[round(z,2) for z in na['z']])),open(f'/tmp/pk/{n}.json','w'));print('trojkaty',len(Q)//3,'pol chodzenia',sum(z>=0 for z in na['z']))
# wersja przeglądarkowa: tylko używane i różne wierzchołki (model samochodu zostawia setki tysięcy luźnych)
q=np.frombuffer(b,'<u2',nv*3).reshape(-1,3);u,inv=np.unique(q[ix.ravel()],axis=0,return_inverse=True);t=inv.reshape(-1,3);t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])];assert len(u)<65536
open(W+'bryla.bin','wb').write(u.astype('<u2').tobytes()+t.astype('<u2').ravel().tobytes());m=json.load(open(W+'siatka.json'));m['nv'],m['nf']=len(u),t.size;json.dump(m,open(W+'siatka.json','w'),separators=(',',':'))
