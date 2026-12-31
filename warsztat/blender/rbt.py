# przeróbka tekstur Rocketbox: trencz, włosy, kolory ubrań
from PIL import Image,ImageFilter
import numpy as np,colorsys,cv2,glob
R='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/'
def L(d,n): return np.asarray(Image.open(glob.glob(f'{R}*/{d}/Textures/{n}.tga')[0]).convert('RGB')).astype(np.float32)/255
def S(n,a): Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save(f'/tmp/mh/rbt/{n}.png')
def hsv(a): return cv2.cvtColor(a,cv2.COLOR_RGB2HSV)
ss=lambda x,a,b:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
G=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)[...,None]
Y,X=np.mgrid[0:2048,0:2048]/2048
lum=lambda a:(a@np.array([.3,.59,.11],np.float32))[...,None]
def sat(a,k): return lum(a)+(a-lum(a))*k
def poly(P,b): m=np.zeros((2048,2048),np.uint8); cv2.fillPoly(m,[(np.array(P)*2048).astype(np.int32)],1); return cv2.GaussianBlur(m.astype(np.float32),(0,0),b)
# detektyw
a=L('Medical_Male_03','m153_body_color'); h=hsv(a); l=lum(a)
coat=(h[...,1]<.13)&(h[...,2]>.42)&(Y<.8865); coat=cv2.morphologyEx(coat.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))
shirt=(h[...,1]>.2)&(h[...,0]>180)&(h[...,0]<240)&(Y>.35)&(Y<.8)
n=np.random.default_rng(1).normal(0,1,(2048,2048)).astype(np.float32); weave=cv2.GaussianBlur(n,(0,0),.8)*.02+cv2.GaussianBlur(n,(0,0),60)*1.6
t=np.clip((l-.36)/.5,0,1.1)**1.35*np.array([.60,.49,.355])*1.0*(1+weave[...,None]); m=G(coat,1.2); o=a*(1-m)+t*m; pk=(abs(X-.5985)<.012)&(abs(Y-.592)<.022); o=np.where(pk[...,None],np.array([.50,.41,.30]),o)
sh=np.clip(l*1.32,0,.86)*np.array([.93,.91,.86]); m=G(shirt,1.2); o=o*(1-m)+sh*m
tie=(Y>.8865)&(X>.37)&(X<.64); o=np.where(tie[...,None],sat(a,.5)*np.array([.62,.34,.32]),o); S('m153_body_color',o)
S('felt_color',(np.array([.27,.235,.20])*(1+weave[...,None]*1.4+cv2.GaussianBlur(n,(0,0),1.5)[...,None]*.12))[:512,:512]); S('band_color',np.ones((8,8,3))*[.05,.04,.035]); S('belt_color',(np.array([.475,.385,.275])*(1+weave[...,None]*2))[:512,:512])
a=L('Police_Male_07','m176_head_color'); S('m176_head_color',sat(a,.82)*np.array([.97,.95,.93]))
# Nadia: siwe włosy, przygaszony kostium
a=L('Business_Female_02','f015_head_color'); sk=poly([(.24,.28),(.31,.24),(.34,.15),(.44,.105),(.56,.11),(.64,.18),(.69,.28),(.76,.28),(.79,.36),(.77,.43),(.83,.5),(1,.5),(1,.76),(0,.76),(0,.5),(.17,.5),(.22,.43),(.20,.36)],7); m=((1-sk)*((Y<.62)|((X>.13)&~((X<.34)&(Y>.86)))))[...,None]; g=np.clip(lum(a)*1.28+.07,0,1)*np.array([.93,.94,.96]); S('f015_head_color',a*(1-m)+g*m)
try: a=np.asarray(Image.open(glob.glob(R+'*/Business_Female_02/Textures/f015_opacity_color.tga')[0]).convert('RGBA')).astype(np.float32)/255; a[...,:3]=np.clip(lum(a[...,:3])*1.25+.06,0,1); S('f015_opacity_color',a)
except Exception as e: print(e)
a=L('Business_Female_02','f015_body_color'); h=hsv(a); red=((h[...,0]>335)|(h[...,0]<12))&(h[...,1]>.38)&(h[...,2]<.6); m=G(red,1.2); S('f015_body_color',a*(1-m)+(sat(a,.62)*np.array([.86,.72,.92]))*m)
# Marek: ciemna kamizelka i sweter
a=L('Male_Adult_05','m009_body_color'); h=hsv(a); hand=(Y>.82)&((X<.24)|(X>.75)); v=(h[...,0]>18)&(h[...,0]<55)&(h[...,2]>.35)&~hand&(Y<.9)|(h[...,0]>24)&(h[...,0]<60)&(X>.27)&(X<.73)&(Y<.78)&(h[...,1]>.12); m=G(v,1.2); o=a*(1-m)+lum(a)*np.array([.36,.35,.36])*m; gr=(h[...,0]>70)&(h[...,0]<170)&(h[...,1]>.15); m=G(gr,1.2); o=o*(1-m)+np.clip(lum(a)*1.7,0,1)*np.array([.62,.42,.36])*m; S('m009_body_color',o)
# Lena: turkusowe włosy, ciemna skóra
a=L('Female_Adult_04','f004_head_color'); sk=poly([(.20,.25),(.30,.2),(.36,.13),(.5,.08),(.64,.13),(.70,.2),(.80,.25),(.80,.40),(1,.47),(1,.65),(.76,.69),(.665,.80),(.62,1),(0,1),(0,.47),(.20,.40)],9); m=(1-sk)[...,None]; g=np.clip(lum(a)**1.25*1.05,0,1)*np.array([.10,.74,.72])+lum(a)**4*.25; S('f004_head_color',a*(1-m)+g*m)
try: a=np.asarray(Image.open(glob.glob(R+'*/Female_Adult_04/Textures/f004_opacity_color.tga')[0]).convert('RGBA')).astype(np.float32)/255; print('op',a.shape); q=lum(a[...,:3]); k=(hsv(a[...,:3])[...,1]>.2)[...,None]; a[...,:3]=np.where(k,q*np.array([.10,.78,.75]),a[...,:3]); S('f004_opacity_color',a)
except Exception as e: print(e)
a=L('Female_Adult_04','f004_body_color'); h=hsv(a); hand=(Y<.32)&((X<.23)|(X>.77)); br=((h[...,0]<30)|(h[...,0]>340))&(h[...,1]>.25)&~hand&~((Y>.42)&(Y<.55)&(abs(X-.5)<.07)&(h[...,2]>.62)); m=G(br,1.2); o=a*(1-m)+lum(a)*np.array([.62,.52,.60])*m; pan=(Y>.56)&((X<.33)|(X>.67)); m=G(pan,2); o=o*(1-m)+lum(o)*np.array([.34,.35,.40])*m; S('f004_body_color',o)
# Bruno: kamizelka barmana, ciemne dłonie
a=L('Business_Male_04','m015_body_color'); hand=(Y>.84)&((X<.25)|(X>.75)); m=G(hand&(hsv(a)[...,1]>.15),2); o=a*(1-m)+(sat(a,.72)**1.5*np.array([.50,.44,.42]))*m; sl=(Y>.42)&(Y<.86)&((X<.28)|(X>.72)); m=G(sl,2); o=o*(1-m)+np.clip(lum(o)*2.1,0,.85)*np.array([.93,.90,.84])*m; S('m015_body_color',o)
a=L('Male_Adult_03','m004_body_color'); S('m004_body_color',sat(a,.55)*.80)
