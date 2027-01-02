# zdjęcia na tablicach śledczych (biuro: n_board, Sadowa: n_board2) i plakat Pamięci z twarzą (n_p3)
from PIL import Image, ImageOps, ImageDraw, ImageFont
import numpy as np, sys
T='/tmp/bl/tex/'; D='/root/w/nowe/warsztat/rendery/dowody/'; Z='/tmp/zi/wy/'; St='/root/w/nowe/warsztat/blender/tekstury/n_board.png'
B0=Image.open(sys.argv[1] if len(sys.argv)>1 else St).convert('RGBA')
# ciemne kartki na szkicu: środek, bok, obrót w stopniach
M=[((1048,142),(150,150),-8),((181,435),(160,138),-3),((1043,415),(190,146),5),((1338,445),(166,154),-1),((753,709),(178,142),-3)]
def tab(zdj,plik):
    b=B0.copy()
    for (c,r,o),f in zip(M,zdj):
        a=Image.open(f).convert('RGB'); w,h=r[0]-14,r[1]-14
        a=ImageOps.fit(a,(w*2,h*2),centering=(.5,.3 if 's_' in f else .5)); g=ImageOps.autocontrast(ImageOps.grayscale(a),cutoff=1)
        a=ImageOps.colorize(g,'#14110e','#efe6d2',mid='#8a8073'); p=Image.new('RGBA',(r[0]*2,r[1]*2),'#ece5d6'); p.paste(a,(14,14)); p=p.rotate(o,expand=True,resample=Image.BICUBIC); p=p.resize((p.width//2,p.height//2),Image.LANCZOS)
        b.alpha_composite(p,(c[0]-p.width//2,c[1]-p.height//2)); ImageDraw.Draw(b).ellipse((c[0]-10,c[1]-r[1]//2-6,c[0]+10,c[1]-r[1]//2+14),fill='#e8304a')
    b.save(T+plik)
tab([Z+'s_edek_1_1.png',D+'witryna.png',D+'kreda.png',Z+'s_cichy_1_1.png',D+'telefon.png'],'n_board.png')
tab([Z+'s_cichy_1_1.png',D+'okno_sadowa.png',Z+'w_bar_0.62_2.png',D+'witryna.png',D+'okno_schody.png'],'n_board2.png')
a=Image.open(T+'n_ad.png').convert('RGB'); a=ImageOps.fit(a,(600,860),centering=(.5,0)); s=Image.open(T+'../tex/n_p3.png').convert('RGB') if 0 else Image.open('/root/w/repo/warsztat/blender/tekstury/n_p3.png').convert('RGB')
k=np.linspace(0,1,170)[:,None,None]; A=np.asarray(a).astype(float); S=np.asarray(s.resize((600,860))).astype(float); m=np.clip(k*3,0,1); A[690:]=A[690:]*(1-m)+S[690:]*m; Image.fromarray(A.round().astype('uint8')).save(T+'n_p3.png')
