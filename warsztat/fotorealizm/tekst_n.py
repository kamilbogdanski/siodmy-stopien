# opisy -> zapisane wektory tekstu (osobno, bo cały model nie mieści się w pamięci)
import torch,json,sys
from diffusers import ZImagePipeline
p=ZImagePipeline.from_pretrained('/tmp/zi/zit',transformer=None,vae=None,torch_dtype=torch.bfloat16)
O=json.load(open('/tmp/zi/opisy.json')); d={}
import os
S_=json.load(open('/tmp/zi/opisy_bylo.json')) if os.path.exists('/tmp/zi/opisy_bylo.json') else {}
if S_: d={k:v for k,v in torch.load('/tmp/zi/opisy.pt').items() if S_.get(k)==O.get(k)}; O={k:v for k,v in O.items() if k not in d}
with torch.no_grad():
    for k,t in O.items():
        e,_=p.encode_prompt(t,device='cpu',do_classifier_free_guidance=False); d[k]=e; print(k,e[0].shape,flush=True)
torch.save(d,'/tmp/zi/opisy.pt')
json.dump(json.load(open('/tmp/zi/opisy.json')),open('/tmp/zi/opisy_bylo.json','w'))
