import sherpa_onnx as s,time,soundfile as sf,sys
d='/tmp/tts/m/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
def tts(n=2):
    c=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin'),num_threads=n)); return s.OfflineTts(c)
def gen(t,x,sid,steps=12,speed=1.):
    g=s.GenerationConfig(); g.sid=sid; g.num_steps=steps; g.speed=speed; g.extra={'lang':'pl'}; a=t.generate(x,g); return a.samples,a.sample_rate
if __name__=='__main__':
    t=tts(3); print('głosy',t.num_speakers)
    import numpy as np
    for i in range(t.num_speakers):
        t0=time.time(); a,r=gen(t,'Wzięłam pana za kogoś innego. Siódmy stopień skrzypi, a ja źle sypiam.',i); a=np.array(a); sf.write(f'p{i}.wav',a,r)
        # wysokość głosu
        w=a[:r*3]; F=[]
        for k in range(0,len(w)-2048,1024):
            q=w[k:k+2048]*np.hanning(2048); 
            if np.abs(q).max()<.05: continue
            ac=np.correlate(q,q,'full')[2047:]; lo,hi=int(r/350),int(r/65); j=lo+ac[lo:hi].argmax(); 
            if ac[j]>.4*ac[0]: F.append(r/j)
        print(i,r,round(len(a)/r,2),'s',round(time.time()-t0,1),'F0',round(float(np.median(F))) if F else None,'szczyt',np.abs(a).max().round(2))
