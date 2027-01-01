# opisy -> zapisane wektory tekstu (osobno, bo cały model nie mieści się w pamięci)
import torch,json,sys
from diffusers import ZImagePipeline
p=ZImagePipeline.from_pretrained('/tmp/zi/zit',transformer=None,vae=None,torch_dtype=torch.bfloat16)
O=json.load(open('/tmp/zi/opisy.json')); d={}
with torch.no_grad():
    for k,t in O.items():
        e,_=p.encode_prompt(t,device='cpu',do_classifier_free_guidance=False); d[k]=e; print(k,e[0].shape,flush=True)
torch.save(d,'/tmp/zi/opisy.pt')
