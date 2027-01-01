# Nagrywa kwestie modelem Chatterbox Multilingual (Resemble AI, MIT): lektor.py część ile_części folder [klucz ...]
# Głosy klonuje z glosy-wzorcowe/<litera>.wav. Wymaga: pip install chatterbox-tts "setuptools<81" pyloudnorm, HF_HUB_DISABLE_XET=1.
import sys,os,json,time,torch,numpy as np,soundfile as sf,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import nagraj as N; from klucz import V
W=os.environ.get('WZORCE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'glosy-wzorcowe'))
#    wzorzec, ekspresja, prowadzenie tempa (mniej = wolniej, swobodniej)
E={'-':('t',.60,.40),'T':('t',.65,.40),'G':('t',.70,.35),'K':('t',.55,.45),'H':('h',.60,.40),'B':('b',.60,.40),'M':('m',.50,.35),'N':('n',.70,.35),'L':('l',.65,.40),'W':('w',.65,.35),'P':('p',.65,.40),'I':('i',.40,.50)}
def model(w=2):
    torch.set_num_threads(w); from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
    m=C.from_pretrained(device='cpu')
    def bf(f,plyn=0):
        def g(*a,**k):
            with torch.autocast('cpu',dtype=torch.bfloat16): r=f(*a,**k)
            return tuple(q.float() if torch.is_tensor(q) and q.is_floating_point() else q for q in r) if plyn else r
        return g
    import gc; m.t3.tfmr.to(torch.bfloat16); gc.collect() # połowa pamięci
    m.t3.inference=bf(m.t3.inference); m.s3gen.flow.inference=bf(m.s3gen.flow.inference,1); return m
def dlugosc(t): return .35+len(t)/14.5 # spodziewana długość w sekundach
def koniec(a,r): # ucina ciszę i szum przed i po kwestii; zostawia ciche spółgłoski na początku („W przedpokoju”) i lekko je podnosi
    n=int(.02*r); f=np.sqrt(np.mean(a[:len(a)//n*n].reshape(-1,n)**2,1)); p=np.percentile(f,95); g=np.nonzero(f>.045*p)[0]; s0=g[0]
    c=[i for i in range(max(0,s0-14),s0) if f[i]>.005*p]; s1=c[0] if c else s0; a=a.copy()
    if c: q=np.ones(len(a)); q[:s0*n]=2.2; k=n//2; q[s0*n-k:s0*n]=np.linspace(2.2,1,k); a*=q.astype(a.dtype)
    e1=max([i for i in range(g[-1],min(len(f),g[-1]+14)) if f[i]>.01*p]) # cichy koniec („znajomych”)
    a=a[max(0,(s1-1)*n):(e1+4)*n].copy(); k=int(.01*r); a[:k]*=np.linspace(0,1,k); k=int(.03*r); a[-k:]*=np.linspace(1,0,k); return a
def paczki(L,B): # ten sam głos i podobna długość, żeby nie liczyć na próżno
    G={}
    for x in L: G.setdefault((x[0]=='I',E[x[0]]),[]).append(x)
    o=[]
    for g in sorted(G):
        q=sorted(G[g],key=lambda x:len(x[1])); o+=[q[i:i+B] for i in range(0,len(q),B)]
    return o
if __name__=='__main__':
    from paczka import zetony; from chatterbox.models.s3tokenizer import drop_invalid_tokens
    n,z,O=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]+'/'; tylko=set(sys.argv[4:]); proba=int(os.environ.get('PROBA','0')); os.makedirs(O,exist_ok=True); N.O=O
    L=[(x['glos'],x['tekst'],x['plik']) for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../przegladarka/dzwiek/glosy/spis.json'),encoding='utf-8'))]
    P=[p for i,p in enumerate(paczki([x for x in L if not tylko or x[2] in tylko],12)) if i%z==n]; P=[[x for x in p if tylko or not os.path.exists(O+x[2]+'.mp3')] for p in P]; P=[p for p in P if p]
    m=model(4//z); m.DEC_COND_LEN=6*24000; t0=time.time(); s=k=0; ost=None
    for i,p in enumerate(P):
        r,e,c=E[p[0][0]]
        if ost!=(r,e): m.prepare_conditionals(f'{W}/{r}.wav',exaggeration=e); ost=(r,e)
        X=[N.mow(x[1]) for x in p]; Z,kon=zetony(m,X,c,limit=[int(25*max(1.2,dlugosc(x)*1.9)) for x in X],seed=1000*proba+i)
        import gc,ctypes; gc.collect(); ctypes.CDLL("libc.so.6").malloc_trim(0)
        for x,q in zip(p,Z):
            with torch.inference_mode(): w,_=m.s3gen.inference(speech_tokens=drop_invalid_tokens(q),ref_dict=m.conds.gen,n_cfm_timesteps=8)
            a=koniec(m.watermarker.apply_watermark(w.squeeze(0).float().numpy(),sample_rate=m.sr),m.sr); s+=N.zapis(x[2],x[0],a.astype(np.float32),m.sr); k+=1
        print(i+1,len(P),k,round(time.time()-t0),round(s),kon.count('limit'),kon.count('powt'),round(int(open('/proc/self/statm').read().split()[1])*4096/1e9,1),flush=True)
        if int(open('/proc/self/statm').read().split()[1])*4096>5.6e9 and i+1<len(P) and not tylko: os.execv(sys.executable,[sys.executable]+sys.argv) # pamięć rośnie: zaczyna od nowa i bierze resztę
    print('KONIEC',flush=True)
