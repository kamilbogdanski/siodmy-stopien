from cast2 import *
_K={}
def klatka_(c,f):
    if c not in _K: _K[c]=clip(c)
    P=dict(_K[c][min(f,len(_K[c])-1)]); return P
def human2(n,c,f,loc,rz=0,fn=None,sub=1,sc=10):
    P=klatka_(c,f); s=cast(n); x=P['_p']; P.pop('raw',None); P.pop('_p'); P['root']=(0,0,x[2]-s.rest[0].translation.z)
    if fn: fn(s,P)
    V=s.pose(P); V[:,2]-=np.percentile(V[:,2],.05); s.V2=V; o=mesh(s,V,sub,loc,rz,sc,n); s.o=o; s.P=P; s.loc=Vector(loc); s.rz=rz; s.sc=sc; return s
def wpoint(s,b,off=(0,0,0)): return s.loc+Matrix.Rotation(s.rz,3,'Z')@((s.G[b].translation+Vector(off))*s.sc)
