import json,math,re
from PIL import Image,ImageDraw
def rys(n):
    r=json.load(open(f'/tmp/mh/rooms/{n}.json')); o=json.load(open(f'/tmp/mh/kopia3112/rooms/{n}.json'))['nav']['z']; im=Image.open(f'/tmp/mh/rooms/{n}.png').convert('RGB').point(lambda v:min(255,int((v/255)**.6*255))); d=ImageDraw.Draw(im,'RGBA'); W,H=im.size; k=W/r['w']; a,e=math.radians(45),math.radians(38); N=r['nav']
    rt=(math.cos(a),math.sin(a),0); up=(-math.sin(a)*math.sin(e),math.cos(a)*math.sin(e),math.cos(e))
    for i,z in enumerate(N['z']):
        if z<0 and o[i]<0: continue
        c=(255,40,40,255) if z<0 else (60,160,255,255) if o[i]<0 else (255,255,0,110); h=z if z>=0 else o[i]
        p=(i%N['w']+N['x']-r['c'][0],i//N['w']+N['y']-r['c'][1],h-r['c'][2]); X,Y=W/2+sum(x*y for x,y in zip(p,rt))*k,H/2-sum(x*y for x,y in zip(p,up))*k; d.ellipse((X-4,Y-4,X+4,Y+4),fill=c)
    im.thumbnail((1000,800)); return im
A=Image.new('RGB',(2000,2100))
for i,n in enumerate(('ulica','lab','bar','biuro','m14','schody')): A.paste(rys(n),(i%2*1000,i//2*700))
A.save('/tmp/a.png')
# punkty podejścia
s=open('/tmp/mh/game/story.js').read(); R=re.split(r"\n(ulica|lab|bar|biuro|m14|schody):\{n:",s)
for n,t in zip(R[1::2],R[2::2]):
    N=json.load(open(f'/tmp/mh/rooms/{n}.json'))['nav']; O=json.load(open(f'/tmp/mh/kopia3112/rooms/{n}.json'))['nav']['z']
    def bl(x,y,Z,h=None): return min((math.hypot(i%N['w']+N['x']-x,i//N['w']+N['y']-y),z) for i,z in enumerate(Z) if z>=0 and (h is None or abs(z-h)<4))
    P=[(m[1],float(m[2]),float(m[3])) for m in re.finditer(r"\{id:'(\w+)'[^\n]*?at:\[(-?[\d.]+),(-?[\d.]+)",t)]+[('wejscie '+m[1],float(m[2]),float(m[3])) for m in re.finditer(r"(start|\w+):\[(-?[\d.]+),(-?[\d.]+),-?[\d.]+\]",t.split('\nenter')[0].split('\nhots')[0])]
    for q,x,y in P:
        a,b=bl(x,y,O),bl(x,y,N['z'])
        if b[0]-a[0]>1.2: print(n,q,(x,y),'bylo',round(a[0],1),'jest',round(b[0],1))
