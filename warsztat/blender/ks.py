from PIL import Image
o=Image.new('RGB',(1840,1010))
for k in range(1,10): o.paste(Image.open(f'k_d_{k}.png').convert('RGB').resize((608,342)),((k-1)%3*613,(k-1)//3*336))
o.save('g.png')
o=Image.new('RGB',(1840,800))
for k in range(1,10): o.paste(Image.open(f'k_p_{k}.png').convert('RGB').resize((200,433)),((k-1)*204,0))
o.save('g2.png')
