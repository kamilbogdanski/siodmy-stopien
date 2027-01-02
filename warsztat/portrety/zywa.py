# portret do rozmowy: portret.webp, arkusz ułożeń ust i powiek mimika.webp, glebia.webp i wymiary do mimika.json
# użycie: zywa.py NAZWA  (wymiary twarzy w tabeli T, w pikselach obrazu wejściowego 832x1040)
import json; exec(open('/tmp/lp/twarz.py').read())
T=json.load(open('/tmp/lp/twarze.json')); CW,CH=288,200
UST=[None,dict(usta=24),dict(usta=46,eee=2),dict(usta=68),dict(usta=22,eee=8),dict(usta=20,uuu=13),dict(usta=5,eee=7)]
OCZ=[None,dict(oczy=-9),dict(oczy=-20),dict(px=-10),dict(px=10),dict(brwi=10,oczy=2)]
def ton(x,g): x=x.astype(np.float32)/255; return np.clip(x**g,0,1)*255
for n in sys.argv[1:]:
    t=T[n]; im=cv2.imread(f'/tmp/zi/wy/p_{n}_0.66_1.png'); g=t.get('gamma',.8); H,W_=im.shape[:2]
    cx,cy,b=t['twarz']; F=Twarz(im,cx,cy,b); inv=cv2.invertAffineTransform(F.M)
    f0=F.klatka(); s2=b/512
    def pelny(x): return cv2.warpAffine(x,inv,(W_,H),flags=cv2.INTER_AREA if s2<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    kor=cv2.GaussianBlur(im.astype(np.float32)-pelny(f0),(0,0),6)
    def zrob(e): return im.astype(np.float32) if e is None else np.clip(pelny(F.klatka(**e))+kor,0,255)
    # kadr 760x950 = ten sam stosunek boków 0,8 co wejście
    ark=np.zeros((CH*4,CW*4,3),np.float32); rec={}
    for naz,lista,w0 in(('usta',UST,0),('oczy',OCZ,2)):
        x,y,rw,rh=t[naz]; rec[naz]=[round(x/W_,4),round(y/H,4),round(rw/W_,4),round(rh/H,4)]
        for i,e in enumerate(lista):
            p=zrob(t.get('wyjatki',{}).get(f'{naz}{i}',e)); M=np.array([[rw/CW,0,x+rw/CW/2-.5],[0,rh/CH,y+rh/CH/2-.5]],np.float32)
            k=cv2.warpAffine(p,M,(CW,CH),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP); r,c=w0+i//4,i%4; ark[r*CH:(r+1)*CH,c*CW:(c+1)*CW]=k
    O='/tmp/lp/wy/'; cv2.imwrite(O+n+'_mimika.png',ton(np.clip(ark,0,255),g))
    a=cv2.imread(O+n+'_a.png',0); a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)),(0,0),1.1); p=ton(im,g); c=np.dstack([p,a]); cv2.imwrite(O+n+'_portret.png',cv2.resize(c,(760,950),interpolation=cv2.INTER_AREA))
    d=np.load(O+n+'_d.npy'); m=a>128; lo,hi=np.percentile(d[m],[2,99]); d=np.clip((d-lo)/(hi-lo),0,1); d=np.where(m,d,0); d=cv2.GaussianBlur(cv2.dilate(d.astype(np.float32),np.ones((15,15))),(0,0),9); cv2.imwrite(O+n+'_glebia.png',cv2.resize(d*255,(190,238),interpolation=cv2.INTER_AREA))
    rec['szyja']=[round(t['szyja'][0]/W_,3),round(t['szyja'][1]/H,3)]; json.dump(rec,open(O+n+'.json','w')); print(n,rec,flush=True)
