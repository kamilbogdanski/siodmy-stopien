# Nagrywa brakujące kwestie ze spisu: python3 nagraj.py część ile_części (na przykład 0 1). Najpierw uruchom zbierz.py.
# Wymaga: ffmpeg, pip install sherpa-onnx numpy soundfile oraz modelu Supertonic 3 (ścieżka w pr.py).
import json,re,sys,os,subprocess,numpy as np,time
from klucz import key
J='zero jeden dwa trzy cztery pięć sześć siedem osiem dziewięć dziesięć jedenaście dwanaście trzynaście czternaście piętnaście'.split()
MN={'00':'zero zero','09':'zero dziewięć','10':'dziesięć','14':'czternaście','31':'trzydzieści jeden','40':'czterdzieści','50':'pięćdziesiąt','58':'pięćdziesiąt osiem'}
HM={'23':'dwudziesta trzecia','22':'dwudziesta druga','00':'zero zero'}; HO={'23':'dwudziestej trzeciej','22':'dwudziestej drugiej','00':'zero zero'}
NOWE=[('dyr. Halski','dyrektor Halski'),('1801','osiemnaście, zero jeden'),('1206','dwanaście, zero sześć'),('00.35','zero zero trzydzieści pięć'),('6.15','szósta piętnaście'),('12 czerwca','dwunastego czerwca'),('J. dla W.','Jot dla Wu.'),('212','dwieście dwanaście'),('M. Morawski','Em Morawski'),('Z. Kania','Zet Kania'),('H. Zaremba','Ha Zaremba'),('W. H.','Wu Ha.'),('L. była','El była'),('N. pilnuje','En pilnuje'),('jasno. N.','jasno. En.'),('dla W. O','dla Wu. O')]
def mow(t):
    for a,b in NOWE: t=t.replace(a,b)
    m=re.match(r'^Dalej \((\d)/(\d)\)$',t)
    if m: return f'Następny temat. {J[int(m[1])]} z {["","jednego","dwóch","trzech","czterech","pięciu"][int(m[2])]}.'.replace('. j','. J').replace('. d','. D').replace('. t','. T').replace('. c','. C').replace('. p','. P')
    t=re.sub(r'\b([Oo]) (\d\d)\.(\d\d)',lambda m:f'{m[1]} {HO[m[2]]} {MN[m[3]]}',t); t=re.sub(r'\b(\d\d)\.(\d\d)\b',lambda m:f'{HM[m[1]]} {MN[m[2]]}',t)
    t=re.sub(r'\b(17|18|20) stycznia',lambda m:{'17':'siedemnastego','18':'osiemnastego','20':'dwudziestego'}[m[1]]+' stycznia',t)
    for a,b in [('1701','siedemnaście, zero jeden'),('114','sto czternaście'),('ECHO-4','echo cztery'),(' 01',' zero jeden'),('T.W.','Te Wu'),('T. Wolski','Tomasz Wolski'),('Tomek W.','Tomek Wu'),('50 procent','pięćdziesiąt procent'),('Nadbrzeżna 7','Nadbrzeżna siedem'),('Nadbrzeżnej 7','Nadbrzeżnej siedem'),('Lokal 14','Lokal czternaście'),('numer 7','numer siedem'),('W. to Wera','Wu to Wera'),('literą W.','literą wu.')]: t=t.replace(a,b)
    t=re.sub(r'\bW\.(?=”)','Wu.',t); t=re.sub(r'\b(\d{1,2})\b',lambda m:J[int(m[1])] if int(m[1])<16 else m[1],t)
    t=re.sub(r'[„”]','',t).replace('...','…'); t=t[0].upper()+t[1:]
    return t if t[-1] in '.?!…:' else t+'.'
# Każda kwestia jest nagrywana zdaniami: z pauzami, zmiennym tempem i kilkoma próbami, z których zostaje najżywsza.
#      głos, tempo, pauza po zdaniu [s], efekty
C={'T':(6,.95,.30,''),'-':(6,.90,.46,'equalizer=f=170:t=q:w=1:g=1.5,'),'H':(7,.92,.34,''),'B':(9,.88,.40,''),'M':(5,.90,.50,'aecho=.9:.6:24|41:.16|.09,'),'N':(2,.92,.42,''),'L':(1,.97,.32,''),'W':(4,.86,.44,'equalizer=f=220:t=q:w=1:g=1.5,'),'I':(0,1.06,.16,''),'P':(8,.88,.42,''),
 'K':(8,.97,.34,'asetrate=44100*.80,aresample=44100,atempo=1.18,tremolo=f=28:d=.35,highpass=f=280,lowpass=f=3000,'),'G':(6,.90,.52,'highpass=f=200,lowpass=f=3800,vibrato=f=1.1:d=.05,')}
GLOSNOSC=-15 # LUFS; wcześniej było ok. -22
PROBY,KROKI=3,8
O=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','przegladarka','dzwiek','glosy'))+'/' # potem skopiuj nowe mp3 także do dzwiek/glosy w Godocie
def zdania(t): # dzieli na zdania i zawieszenia głosu; bardzo krótkie zostają z sąsiadem
    o=[]
    for z in re.findall(r'.+?(?:…|[.?!]+)(?=\s|$)|.+$',t):
        z=z.strip()
        if o and (len(o[-1])<9 or len(z)<7): o[-1]+=' '+z
        elif z: o.append(z)
    return o
def ton(a,r): # przebieg wysokości głosu w półtonach
    F=[]
    n=int(r*.046); st=n//2
    for k in range(0,len(a)-n,st):
        q=a[k:k+n]
        if np.abs(q).max()<.06: continue
        q=q*np.hanning(n); f=np.fft.rfft(q,2*n); ac=np.fft.irfft(f*np.conj(f))[:n]; lo,hi=int(r/350),int(r/65); j=lo+ac[lo:hi].argmax()
        if ac[j]>.45*ac[0]: F.append(r/j)
    if len(F)<8: return None
    F=np.array(F); s=12*np.log2(F/np.median(F)); return s[abs(s)<8]
def ocena(a,r,z): # żywa melodia, a na końcu zdania opadnięcie głosu (albo wzniesienie w pytaniu)
    s=ton(a,r)
    if s is None or len(s)<8: return 0
    k=max(3,len(s)//6); kon=s[-k:].mean()-s[:-k].mean(); return min(s.std(),3.8)+(.35 if z[-1]=='?' else -.35)*np.clip(kon,-4,4)
def utnij(a,r):
    e=np.abs(a); i=np.nonzero(e>e.max()*.02)[0]; a=a[max(0,i[0]-int(.02*r)):i[-1]+int(.07*r)].copy(); n=int(.012*r); a[:n]*=np.linspace(0,1,n); a[-n:]*=np.linspace(1,0,n); return a
def kwestia(T,gen,w,t,proby=PROBY):
    sid,tempo,pauza,_=C[w]; Z=zdania(mow(t)); o=[]; los=int(key(w,t)[:5],36)
    for i,z in enumerate(Z):
        x=tempo*(1+((los>>i)%5-2)*.012)*(.95 if len(z)<22 else 1)*(.965 if i==len(Z)-1 and i else 1)
        P=[]
        for _ in range(1 if w=='I' else proby):
            a,r=gen(T,z,sid,KROKI if w!='I' else 8,x); a=utnij(np.asarray(a,np.float32),r); P.append((ocena(a,r,z),a))
        a=max(P,key=lambda q:q[0])[1]; a=a*(.13/np.sqrt(np.mean(a[np.abs(a)>.03*np.abs(a).max()]**2)))*(1 if i%2==0 else .94); o.append(a)
        if i<len(Z)-1: o.append(np.zeros(int(r*pauza*(1.45 if '…' in z[-2:] else 1.1 if len(z)<22 else 1)),np.float32))
    return np.concatenate(o),r
def zapis(k,w,a,r):
    f=C[w][3]+'highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=.09:ratio=3:attack=6:release=140:makeup=1'
    b=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(r),'-ac','1','-i','-','-af',f,'-f','f32le','-ar',str(r),'-'],input=a.tobytes(),capture_output=True).stdout,np.float32)
    import pyloudnorm as pl
    L=pl.Meter(r).integrated_loudness(np.tile(b,max(1,int(np.ceil(3*r/len(b))))).astype(np.float64)); b=(b*10**((GLOSNOSC-L)/20)).astype(np.float32)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(r),'-ac','1','-i','-','-af','alimiter=limit=.86:attack=3:release=60:level=0','-ar','32000','-b:a','48k','-c:a','libmp3lame',O+k+'.mp3'],input=b.tobytes()); return len(b)/r
if __name__=='__main__': # python3 nagraj.py część ile_części [klucz ...]
    n,m=int(sys.argv[1]),int(sys.argv[2]); tylko=set(sys.argv[3:]); L=[(x['glos'],x['tekst'],x['plik']) for x in json.load(open(O+'spis.json',encoding='utf-8'))]
    L=[x for x in L if (x[2] in tylko if tylko else not os.path.exists(O+x[2]+'.mp3'))]; L=sorted(L,key=lambda x:(x[0]=='I',-len(x[1])))[n::m]
    from pr import tts,gen; T=tts(1); t0=time.time(); s=0
    for i,(w,t,k) in enumerate(L):
        a,r=kwestia(T,gen,w,t,PROBY+2 if tylko else PROBY); s+=zapis(k,w,a,r)
        if i%10==0: print(i,len(L),round(time.time()-t0),round(s),flush=True)
    print('KONIEC',flush=True)
