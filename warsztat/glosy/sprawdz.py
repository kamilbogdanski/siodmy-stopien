# spr3.py i n folder wątki : zgodność nagrań z tekstem
import json,sys,os,re,subprocess,numpy as np,difflib
os.chdir('/tmp/tts'); sys.path[:0]=['/root/g/siodmy-stopien/warsztat/glosy','/tmp/tts']; from asr import asr,tr; import nagraj as nn
i,n,G=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]+'/'; T=json.load(open('/root/g/siodmy-stopien/dzwiek/glosy/spis.json')); os.makedirs(G+'spr',exist_ok=True); R=asr(1); nz=lambda s:re.sub(r'[^\w]','',s.lower())
def mw(h):
    try: return nn.mow(h)
    except Exception: return h
for x in T[i::n]:
    f=G+x['plik']+'.mp3'
    if not os.path.exists(f): continue
    q=f"{G}spr/{x['plik']}-{int(os.path.getmtime(f))}"
    if os.path.exists(q): continue
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
    h=tr(R,np.r_[a[:28*16000],np.zeros(8000,np.float32)],16000); s=difflib.SequenceMatcher(None,nz(nn.mow(x['tekst'])),nz(mw(h)),False).ratio(); open(q,'w').write(f"{s:.2f}\t{x['plik']}\t{x['glos']}\t{len(a)/16000:.1f}\t{x['tekst']}\t{h}\n")
