# pokoje: surowe siatki i mapy; postacie: glb i tekstury (na podstawie r2/narz/glb.py)
import sys,json,os,numpy as np,re,concurrent.futures as cf
src=open('/root/w/r2/narz/glb.py').read().split("if __name__=='__main__'")[0].replace("D='/tmp/gd/siodmy/zasoby/'","D='/tmp/pk/'")
exec(src)
P='/root/w/gra/'
os.makedirs('/tmp/pk',exist_ok=True)
srgb=lambda l:np.where(l<=.0031308,l*12.92,1.055*np.maximum(l,1e-9)**(1/2.4)-.055)
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
KADR=dict(komisariat=(.15,.12),sadowa=(.15,.12),willa=(.12,.08),cmentarz=(.3,.05),biuro=(.2,.15),ulica=(.25,.0),bar=(.15,.1),schody=(.1,.1),m14=(.15,.1),lab=(.2,.1))
def bryla(n,zr):
    m=json.load(open(zr+f'{n}.json'));b=open(zr+f'{n}.bin','rb').read();nv,nf=m['nv'],m['nf']
    p=np.frombuffer(b,'<u2',nv*3).reshape(-1,3)/65535.;lo,hi=np.array(m['lo']),np.array(m['hi']);p=lo+p*(hi-lo)
    ix=np.frombuffer(b,'<u4' if nv>65535 else '<u2',nf,nv*6).astype('<u4').reshape(-1,3)
    Q=p[ix].reshape(-1,3);q=Q-np.array(m['c']);W=m['w'];H=W*m['res'][1]/m['res'][0];uv=np.stack([q@RT/W+.5,.5-q@UP/H],-1)
    T=Q.reshape(-1,3,3);nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(nn,axis=1);ok=l>1e-7
    N=np.repeat(nn/np.maximum(l,1e-9)[:,None],3,0);k=np.repeat(ok,3);Q,uv,N=Q[k],uv[k],N[k]
    open(f'/tmp/pk/{n}.raw','wb').write(np.array([len(Q)],'<u4').tobytes()+yup(Q).astype('<f4').tobytes()+(yup(N)*10).astype('<f4').tobytes()+uv.astype('<f4').tobytes())
    na=json.load(open(f'/root/w/mod/siodmy-stopien/scenografia/{n}/siatka.json'))['nav'];y=lambda q:[round(q[0]*.1,4),round(q[2]*.1,4),round(-q[1]*.1,4)]
    L=sorted([[x,yy,z,h,min(e,9000)] for x,yy,z,h,e in m['lights']],key=lambda a:-a[4])[:8]
    json.dump(dict(srodek=y(m['c']),szer=W*.1,wys=H*.1,deszcz=bool(m.get('rain')),swiatla=[y(l[:3])+[l[3],l[4]] for l in L],poswiaty=[y([l[0],l[1],max(4,l[2]*.7)])+[l[3],l[4]] for l in m['lights'] if l[4]>1200][:9],siatka=dict(x=na['x'],y=na['y'],w=na['w'],h=na['h'],z=[round(z,2) for z in na['z']])),open(f'/tmp/pk/{n}.json','w'),separators=(',',':'))
def obrazy(n):
    d=P+f'scenografia/{n}/';os.makedirs(d,exist_ok=True)
    R=S+'rooms/'
    if os.path.exists(R+n+'.ok'):
        im=Image.open(R+f'{n}.png').convert('RGB');w,h=im.size;im.save(d+'tlo.webp',quality=95,method=4)
        al=Image.open(R+f'{n}_alb.png').convert('RGB');al.resize((w//2,h//2),3).save(d+'kolor.webp',quality=88,method=4)
        I=np.load(R+f'{n}_hdr.npz')['i'].astype(np.float32).max(2);s=lin(np.asarray(im,np.float32)/255).max(2)
        # ile razy jaśniej niż na obrazie: tylko tam, gdzie kamera widziała źródło światła
        r=I/np.maximum(s,.05);med=np.median(r[(s>.1)&(s<.4)]) if ((s>.1)&(s<.4)).any() else 1
        e=np.clip(np.log2(np.maximum(r/med,1e-3)),0,4)/4*np.clip((I/med-.55)/.6,0,1)
        Image.fromarray((e*255).astype(np.uint8)).resize((w//2,h//2),4).save(d+'energia.webp',quality=90,method=4)
        nn=np.load(R+f'{n}_norm.npz')['n'].astype(np.float32);nn=np.stack([nn[...,0],nn[...,2],-nn[...,1]],-1)
        Image.fromarray(((np.clip(nn,-1,1)*.5+.5)*255).astype(np.uint8)).resize((w//2,h//2),4).save(d+'normalne.webp',quality=88,method=4)
        print(n,w,h,'med',round(float(med),2),'energia>0:',round(float((e>.05).mean())*100,2),'% max',round(float(e.max()),2))
    else:
        M='/root/w/mod/siodmy-stopien/scenografia/'+n+'/';im=Image.open(M+'tlo.webp').convert('RGB');im.save(d+'tlo.webp',quality=90);Image.open(M+'albedo.webp').save(d+'kolor.webp',quality=88)
        Image.new('L',(8,8)).save(d+'energia.webp');Image.new('RGB',(8,8),(128,128,128)).save(d+'normalne.webp');print(n,'STARE',im.size)
    W,H=im.size;k=KADR[n];im.crop((int(W*k[0]),int(H*k[1]),int(W*(k[0]+.62)),int(H*k[1]+W*.62*9/16))).resize((640,360),3).save(d+'mapa.webp',quality=88)
def zrodlo(n):
    if os.path.exists(S+f'rooms/{n}.ok'): return S+'rooms/'
    M='/root/w/mod/siodmy-stopien/scenografia/'+n+'/';t=f'/tmp/pk/z_{n}/';os.makedirs(t,exist_ok=True)
    m=json.load(open(M+'siatka.json'));m['lights']=json.load(open(M+'swiatla.json'));
    if n in('ulica','cmentarz'): m['rain']=1
    json.dump(m,open(t+n+'.json','w'));open(t+n+'.bin','wb').write(open(M+'bryla.bin','rb').read());return t
if __name__=='__main__':
    co=sys.argv[1:]
    MI='schody ulica bar biuro m14 lab komisariat sadowa willa cmentarz'.split()
    if 'postacie' in co:
        for n in 'tomasz nadia marek lena bruno halski wera kania'.split():
            os.makedirs(D+'postacie',exist_ok=True);K=f'/root/w/nak/rendery/rx_kania'
            if n=='kania':
                import shutil
                for e in ('.bin','.json','_c.png','_n.png'): shutil.copyfile(K+e,S+f'rooms/rx_kania{e}')
            postac(n);d=P+f'postacie/{n}/';os.makedirs(d,exist_ok=True);os.replace(D+f'postacie/{n}.glb',d+'model.glb')
            Image.open(D+f'postacie/{n}_kolor.png').save(d+'kolor.webp',quality=94,method=4,exact=True);Image.open(D+f'postacie/{n}_faktura.png').save(d+'faktura.webp',lossless=True,method=3);print(n,os.path.getsize(d+'model.glb'),Image.open(d+'kolor.webp').mode)
    R=[r for r in MI if r in co or 'wszystkie' in co]
    for n in R: bryla(n,zrodlo(n)); obrazy(n)
