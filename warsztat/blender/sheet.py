from PIL import Image
a='title intro choice inter pick hit board map ulica schody'.split()
o=Image.new('RGB',(5*330,2*714))
for i,n in enumerate(a): o.paste(Image.open(f'z_p_{n}.png').convert('RGB').resize((326,706)),(i%5*330,i//5*714))
o.save('g.png')
b='title intro choice inter board map m14 lab'.split()
o=Image.new('RGB',(2*900,4*508))
for i,n in enumerate(b): o.paste(Image.open(f'z_d_{n}.png').convert('RGB').resize((896,504)),(i%2*900,i//2*508))
o.save('g2.png')
