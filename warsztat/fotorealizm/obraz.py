# fotorealizm: render postaci -> zdjęcie (Z-Image-Turbo, img2img). obraz.py nazwa:siła:ziarno ...
import torch,sys,time,json
from PIL import Image
from diffusers import ZImageImg2ImgPipeline,ZImageTransformer2DModel
torch.set_num_threads(4)
K='/tmp/zi/'; D=torch.load(K+'opisy.pt')
t=time.time(); tr=ZImageTransformer2DModel.from_pretrained(K+'tr16',torch_dtype=torch.bfloat16,low_cpu_mem_usage=True); p=ZImageImg2ImgPipeline.from_pretrained(K+'zit',transformer=tr,text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16); p.vae.to(torch.float32) if 0 else None; print('model',time.time()-t,flush=True)
for a in sys.argv[1:]:
    n,s,z=a.split(':')[:3]; kr=int(a.split(':')[3]) if a.count(':')>2 else 9; t=time.time(); im=Image.open(K+'we/'+n+'.png').convert('RGB'); w,h=[v//16*16 for v in im.size]; im=im.resize((w,h),3)
    o=p(prompt=None,prompt_embeds=D[n],image=im,strength=float(s),width=w,height=h,num_inference_steps=kr,guidance_scale=0.0,generator=torch.Generator().manual_seed(int(z))).images[0]; f=f'{K}wy/{n}_{s}_{z}.png'; o.save(f); print('OK',f,round(time.time()-t),flush=True)
