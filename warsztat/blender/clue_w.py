# tekstury trzech nowych dowodów
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,glob,sys
T='/tmp/bl/tex/'; rg=np.random.default_rng(4)
def ttf(p,o):
    from fontTools.ttLib import TTFont
    f=TTFont(p); f.flavor=None; f.save(o); return o
def papier(w,h,c,st=.05):
    n=Image.fromarray((rg.random((h//24,w//24))*255).astype(np.uint8)).resize((w,h),Image.BICUBIC); m=Image.fromarray((rg.random((h//2,w//2))*255).astype(np.uint8)).resize((w,h)); a=np.ones((h,w,3))*np.array(c); a*=1+st*(np.asarray(n)[...,None]/255-.5)*2+.05*(np.asarray(m)[...,None]/255-.5); return a
import os
cp=ttf(glob.glob('/tmp/fnt/*courier-prime*/package/files/courier-prime-latin-ext-400-normal.woff2')[0],'/tmp/mh/cpx.ttf'); cl=ttf(glob.glob('/tmp/fnt/*courier-prime*/package/files/courier-prime-latin-400-normal.woff2')[0],'/tmp/mh/cpl.ttf')
import tarfile
if not glob.glob('/tmp/fnt/cav/*'): os.makedirs('/tmp/fnt/cav'); tarfile.open('/tmp/bl/fontsource-caveat-6.0.1.tgz').extractall('/tmp/fnt/cav')
g=glob.glob('/tmp/fnt/cav/package/files/*latin*700*normal.woff2'); hx=ttf([x for x in g if 'ext' in x][0],'/tmp/mh/hx.ttf'); hl=ttf([x for x in g if 'ext' not in x and 'cyr' not in x][0],'/tmp/mh/hl.ttf')
def pis(d,x,y,t,s,c,A,B):
    a,b=ImageFont.truetype(A,s),ImageFont.truetype(B,s)
    for q in t: f=b if ord(q)>255 else a; d.text((x,y),q,font=f,fill=c); x+=d.textlength(q,font=f)
    return x
# liścik
W,H=1200,900; im=Image.fromarray(np.clip(papier(W,H,(214,196,160),.09),0,255).astype(np.uint8)); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); ink=(26,30,62,235)
pis(d,110,130,'Dziś, 22.50, przy oknie.',116,ink,hl,hx); pis(d,110,290,'Przyniosę resztę papierów.',116,ink,hl,hx); pis(d,760,480,'W.',190,ink,hl,hx)
im.paste(L,(0,0),L)
k=Image.new('L',(W,H),0); d=ImageDraw.Draw(k) # odcisk ust
def usta(g):
    p=[]
    for i in range(61):
        u=i/60*2-1; p.append((330+u*170,650-(62*(1-abs(u)**1.9)-26*np.exp(-(u/.16)**2))))
    for i in range(60,-1,-1): u=i/60*2-1; p.append((330+u*170,652+72*(1-abs(u)**2.2)))
    return p
d.polygon(usta(0),fill=255); d.line([(330+u*160,652+8*np.cos(u*7)) for u in np.linspace(-1,1,40)],fill=0,width=11)
for i in range(46): x=175+i*7; d.line([(x,560),(330+(x-330)*.86,650),(330+(x-330)*.93,740)],fill=int(rg.integers(60,190)),width=int(rg.integers(1,4)))
k2=Image.new('L',(W,H),0); ImageDraw.Draw(k2).polygon(usta(0),fill=255); from PIL import ImageChops; k=ImageChops.multiply(k,k2)
K=np.asarray(k.filter(ImageFilter.GaussianBlur(2.2)).rotate(-9,center=(330,650)),float)/255; n=np.asarray(Image.fromarray((rg.random((H//5,W//5))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC),float)/255; K=K*np.clip(.45+n*.85,0,1); a=np.asarray(im,float); a=a*(1-K[...,None]*.88)+np.array([158,16,30])*K[...,None]*.88
for x in(400,802): a[:,x-2:x+3]*=np.array([.80,.86,.93,.88,.84])[None,:,None]
a[448:453]*=np.array([.8,.88,.95,.9,.86])[:,None,None]
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(T+'n_liscik.png')
# akt własności
W,H=1240,1700; im=Image.fromarray(np.clip(papier(W,H,(222,212,188),.05),0,255).astype(np.uint8)); d=ImageDraw.Draw(im); c=(34,30,28); f=lambda x,y,t,s=36,q=c: pis(d,x,y,t,s,q,cl,cp)
d.rectangle((60,60,W-60,H-60),outline=(60,72,104),width=5); d.rectangle((78,78,W-78,H-78),outline=(60,72,104),width=2)
f(300,160,'PAMIĘĆ, SPÓŁKA AKCYJNA',50,(40,52,90)); f(350,270,'AKT WŁASNOŚCI',68); d.line((150,370,W-150,370),fill=(60,72,104),width=3)
for i,t in enumerate(['Data: 20 stycznia','','Oddaje:   Janusz Halski, dyrektor','Dostaje:  Wera Halska, żona','','Ilość:    50 procent firmy','Cena:     0','','Powód:    podziękowanie']): f(160,430+i*76,t,42)
d.rectangle((140,1130,W-140,1132),fill=c); f(160,1160,'Podpisy',32); pis(d,170,1230,'J. Halski',120,(30,32,60),hl,hx); x=pis(d,680,1200,'W. Halska',150,(30,32,60),hl,hx)
S=Image.new('RGBA',(W,H),(0,0,0,0)); q=ImageDraw.Draw(S); q.ellipse((840,1380,1090,1630),outline=(150,26,34,200),width=9); q.ellipse((866,1406,1064,1604),outline=(150,26,34,190),width=4); pis(q,900,1470,'PAMIĘĆ',40,(150,26,34,210),cl,cp); im.paste(S,(0,0),S); im.save(T+'n_udzialy.png')
a=Image.open(T+'n_liscik.png').resize((760,570)); W_=Image.new('RGB',(1190,570)); W_.paste(a,(0,0)); W_.paste(im.resize((416,570)),(770,0)); W_.save('/tmp/mh/ark.png')
# nowe zdjęcie ze schodów
s=Image.open('/tmp/mh/rooms/schody.png').convert('RGB'); o=Image.open(T+'n_fot.png'); print(s.size,o.size); o.convert('RGB').resize((600,450)).save('/tmp/mh/ark1.png')
