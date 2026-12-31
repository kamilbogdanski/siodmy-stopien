from PIL import Image,ImageOps,ImageFilter,ImageDraw
import random,sys
random.seed(4);W,H=1240,940
im=Image.new('RGB',(W,H),'#3a3a38');d=ImageDraw.Draw(im)
for _ in range(60): x,y,r=random.randint(0,W),random.randint(0,430),random.randint(10,46); d.ellipse((x-r,y-r,x+r,y+r),fill=random.choice(['#8a8a80','#6a6a64','#c8c8bc']))
im=im.filter(ImageFilter.GaussianBlur(9))
for n,x,s,b in (('o_male_casualsuit05_marek',-190,1.0,11),('o_toigo_female_double-breasted_suit_nadia',700,1.0,11),('F_halski',160,1.3,0)):
    f=f'/tmp/mh/out/{n}.png'
    p=Image.open(f).resize((int(760*s),int(950*s))); p=p.filter(ImageFilter.GaussianBlur(b)) if b else p; im.paste(p,(x,H-int((860 if n[0]=="F" else 780)*s)),p)
g=ImageOps.autocontrast(ImageOps.grayscale(im),cutoff=1);g=ImageOps.colorize(g,'#14110d','#f0e6d0',mid='#857a68');d=ImageDraw.Draw(g)
from PIL import ImageFont
g.save('/tmp/bl/tex/n_por.png');g.resize((620,470)).save('/tmp/mh/g.png')
