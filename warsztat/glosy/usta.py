# Ruch ust do nagrań: dla każdego mp3 zapisuje ciąg cyfr, 20 na sekundę (0 zamknięte, 1-3 coraz szerzej, 4 „e/i”, 5 „o/u”, 6 „s/f”).
# python3 warsztat/glosy/usta.py   ->  dzwiek/glosy/usta.txt i przegladarka/dzwiek/glosy/usta.json. Potrzebne: ffmpeg, numpy.
import os,json,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))+'/'; G=R+'przegladarka/dzwiek/glosy/'; SR=16000; H=SR//20; N=1024
def usta(n):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',G+n+'.mp3','-ac','1','-ar',str(SR),'-f','s16le','-'],stdin=subprocess.DEVNULL,capture_output=True).stdout,'<i2').astype(np.float32)/32768
    k=int(np.ceil(len(a)/H)); a=np.pad(a,(N//2,N)); w=np.hanning(N); F=np.array([np.abs(np.fft.rfft(a[i*H:i*H+N]*w))**2 for i in range(k)])+1e-12; f=np.fft.rfftfreq(N,1/SR)
    p=lambda x,y:F[:,(f>=x)&(f<y)].sum(1)
    e=np.sqrt(p(120,4000)); m=np.percentile(e,92)+1e-9; g=e/m; s=p(3800,8000)/F.sum(1); jas=p(1500,3200)/(p(250,900)+1e-9); q=np.quantile(jas[g>.25],(.25,.72)) if (g>.25).sum()>8 else (0,9)
    o=[]
    for i in range(k):
        if s[i]>.34 and g[i]<.9 and F[i].sum()>.004*F.sum(1).max(): c=6
        elif g[i]<.1: c=0
        elif g[i]<.26: c=1
        elif jas[i]>=q[1]: c=4
        elif jas[i]<=q[0] and g[i]<.85: c=5
        else: c=2 if g[i]<.68 else 3
        o.append(c)
    for i in range(1,k-1):          # pojedyncze mignięcia wyglądają nerwowo
        if o[i-1]==o[i+1]!=o[i] and abs(g[i]-g[i-1])<.25: o[i]=o[i-1]
    return n,''.join(map(str,o)).rstrip('0')
if __name__=='__main__':
    L=[x['plik'] for x in json.load(open(G+'spis.json')) if os.path.exists(G+x['plik']+'.mp3')]
    with ThreadPoolExecutor(2) as t: d=dict(t.map(usta,L))
    for z in (G+'usta.json',R+'dzwiek/glosy/usta.txt'): json.dump(d,open(z,'w'),separators=(',',':'),sort_keys=True)
    c=''.join(d.values()); print(len(d),'nagrań',len(c),'znaków',{k:round(c.count(k)/len(c),2) for k in '0123456'})
