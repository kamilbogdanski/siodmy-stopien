import torch; from diffusers import ZImageTransformer2DModel
m=ZImageTransformer2DModel.from_pretrained('/tmp/zi/zit/transformer',torch_dtype=torch.bfloat16,low_cpu_mem_usage=True); m.save_pretrained('/tmp/zi/tr16'); print('OK bf')
