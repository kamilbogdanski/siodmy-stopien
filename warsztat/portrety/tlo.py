# wycina tło portretu (BiRefNet, MIT) i liczy mapę głębi (Depth Anything V2 Small, Apache 2.0)
import sys,numpy as np,cv2,torch,os
from PIL import Image
torch.set_num_threads(int(os.environ.get('TH','2')))
from transformers import AutoModelForImageSegmentation,pipeline
D=pipeline('depth-estimation','depth-anything/Depth-Anything-V2-Small-hf')
B=AutoModelForImageSegmentation.from_pretrained('ZhengPeng7/BiRefNet',trust_remote_code=True).float().eval()
for n in sys.argv[1:]:
    im=Image.open(f'/tmp/zi/wy/p_{n}_0.66_1.png').convert('RGB')
    x=np.asarray(im.resize((1024,1024)),np.float32)/255; x=(x-[.485,.456,.406])/[.229,.224,.225]
    with torch.no_grad(): a=B(torch.tensor(x).float().permute(2,0,1)[None])[-1].sigmoid()[0,0].numpy()
    a=cv2.resize(a,im.size); d=np.asarray(D(im)['predicted_depth'].float()).squeeze(); d=cv2.resize(d,im.size)
    os.makedirs('/tmp/lp/wy',exist_ok=True); cv2.imwrite(f'/tmp/lp/wy/{n}_a.png',(a*255).astype('uint8')); np.save(f'/tmp/lp/wy/{n}_d.npy',d); print(n,a.mean(),d.min(),d.max(),flush=True)
