# czy z wejścia da się dojść do każdego punktu; punkty z gry web i ze scen Godota
import json,re,math
from collections import deque
s=open('/tmp/mh/game/story.js').read(); R=re.split(r"\n(ulica|lab|bar|biuro|m14|schody):\{n:",s)
for n,t in zip(R[1::2],R[2::2]):
    N=json.load(open(f'/tmp/mh/rooms/{n}.json'))['nav']; Z=N['z'];w=N['w']
    st=[float(v) for v in re.search(r"start:\[(-?[\d.]+),(-?[\d.]+)",t).groups()]
    def near(x,y,h=None): return min((((i%w+N['x']-x)**2+(i//w+N['y']-y)**2+(0 if h is None else ((z-h)*1.5)**2))**.5,i) for i,z in enumerate(Z) if z>=0)
    q=deque([near(*st)[1]]);S=set(q)
    while q:
        c=q.popleft()
        for d in (1,-1,w,-w):
            k=c+d
            if 0<=k<len(Z) and abs(k%w-c%w)<=1 and Z[k]>=0 and k not in S and abs(Z[k]-Z[c])<=4: S.add(k); q.append(k)
    P=[('web '+m[1],float(m[2]),float(m[3]),None if not m[4] else float(m[4][1:])) for m in re.finditer(r"\{id:'(\w+)'[^\n]*?at:\[(-?[\d.]+),(-?[\d.]+)(,-?[\d.]+)?\]",t)]
    g=open(f'/tmp/gd/siodmy/sceny/wnetrza/{n}.tscn').read()
    for m in re.finditer(r'name="(\w+)"[^\[]*?stan_przy = Vector3\(([^)]*)\)',g): x,y,z=[float(v) for v in m[2].split(',')]; P.append(('godot '+m[1],x*10,-z*10,y*10))
    bad=[(p,round(near(p[1],p[2],p[3])[0],1)) for p in P if near(p[1],p[2],p[3])[1] not in S]
    print(n,'pol',sum(z>=0 for z in Z),'osiagalne',len(S),'punktow',len(P),'ODCIETE',bad)
