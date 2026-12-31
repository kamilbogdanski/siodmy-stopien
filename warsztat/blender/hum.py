# postacie z danych MakeHuman (CC0): siatka, cele, ubrania, włosy, poza
import bpy, gzip, json, struct, os, math
import numpy as np
from mathutils import Matrix, Vector, Euler
A='/tmp/mh/A/'
DT={'Uint32Array':'<u4','Float32Array':'<f4','Uint8Array':'u1','Uint16Array':'<u2'}
def pack(f):
    d=gzip.open(A+f).read(); n=struct.unpack('<I',d[4:8])[0]; h=json.loads(d[8:8+n]); o=8+n
    o=(o+3)//4*4 if len(d)-o!=max(a['offset']+a['length']*np.dtype(DT[a['type']]).itemsize for a in h['arrays']) else o
    return h['meta'],{a['name']:np.frombuffer(d,DT[a['type']],a['length'],o+a['offset']) for a in h['arrays']}
BM,B=pack('base.pack'); TM,TA=pack('targets.pack'); CAT=json.load(open(A+'catalog.json'))
BASE=B['positions'].reshape(-1,3).astype(np.float64); FV=B['faceVerts'].reshape(-1,4); FU=B['faceUVs'].reshape(-1,4); UV=B['uvs'].reshape(-1,2)
NB=13380; BONES=BM['bones']; BI={b['name']:i for i,b in enumerate(BONES)}; J=BM['joints']
W=np.zeros((len(BASE),len(BONES)))
_o=B['wOff']
for i in range(len(BASE)): W[i,B['wBone'][_o[i]:_o[i+1]]]=B['wVal'][_o[i]:_o[i+1]]
W/=np.maximum(W.sum(1,keepdims=True),1e-9)
def target(v,name,w):
    if abs(w)<1e-4 or name not in TM['targets']:
        if name not in TM['targets']: print('BRAK CELU',name)
        return
    o,n,s=TM['targets'][name]; q=slice(o,o+n); i=np.cumsum(TA['idx'][q].astype(np.int64))
    f=lambda a: (TA[a+'lo'][q].astype(np.uint16)|(TA[a+'hi'][q].astype(np.uint16)<<8)).astype(np.int16).cumsum(dtype=np.int64).astype(np.int16).astype(np.float64)*s
    v[i]+=w*np.stack([f('x'),f('y'),f('z')],1)
def body(sex='male',age=.5,muscle=.5,weight=.5,height=.5,extra={}):
    """age 0..1: 0.5 = 25 lat, 1 = starość"""
    v=BASE.copy(); old=max(0,(age-.5)*2); ages={'young':1-old,'old':old}
    def tri(x,a,b,c): return {a:max(0,1-2*x),b:1-abs(2*x-1),c:max(0,2*x-1)}
    ms=tri(muscle,'minmuscle','averagemuscle','maxmuscle'); ws=tri(weight,'minweight','averageweight','maxweight')
    for a,wa in ages.items():
        if wa: target(v,f'macrodetails/caucasian-{sex}-{a}',wa)
        for m,wm in ms.items():
            for g,wg in ws.items():
                k=wa*wm*wg
                if k<1e-4: continue
                target(v,f'macrodetails/universal-{sex}-{a}-{m}-{g}',k)
                if height!=.5: target(v,f'macrodetails/height/{sex}-{a}-{m}-{g}-'+('maxheight' if height>.5 else 'minheight'),k*abs(height-.5)*2)
    for t,w in extra.items():
        for q in ([t] if '*' not in t else [t.replace('*','l'),t.replace('*','r')]): target(v,q,w)
    return v
def pose_mats(v,pose):
    """pose: {kość:(rx,ry,rz) w stopniach, osie świata MH: x w prawo postaci (lewa strona ciała), y w górę, z do przodu}"""
    hd=[v[J[b['head']]].mean(0) for b in BONES]; G=[None]*len(BONES)
    def get(i):
        if G[i] is not None: return G[i]
        b=BONES[i]; p=np.eye(4) if b['parent'] is None else get(BI[b['parent']]); r=pose.get(b['name'])
        if r is not None:
            R=np.eye(4); R[:3,:3]=(p[:3,:3].T@r) if isinstance(r,np.ndarray) else np.array(Euler([math.radians(a) for a in r],'XYZ').to_matrix()); T=np.eye(4); T[:3,3]=hd[i]; Ti=np.eye(4); Ti[:3,3]=-hd[i]; p=p@T@R@Ti
        G[i]=p; return p
    return np.stack([get(i) for i in range(len(BONES))])
def _fr(a,k): a=a/np.linalg.norm(a); k=k-a*(k@a); k=k/np.linalg.norm(k); return np.stack([a,k,np.cross(a,k)],1)
def _ax(k,t): k=k/np.linalg.norm(k); K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def arms(v,up=(.17,-1,-.03),fore=(.03,-1,.17),hand=(-.05,-1,.16),curl=(.30,.42,.30),spread=.03):
    """swobodnie opuszczone ręce: dłoń zwrócona do uda, palce lekko zgięte"""
    P={'upperleg01.L':(0,0,-4.2),'upperleg01.R':(0,0,4.2),'foot.L':(0,0,4.2),'foot.R':(0,0,-4.2)}; h=lambda n:v[J[n+'____head']].mean(0)
    for S,sg in (('L',1),('R',-1)):
        m=np.array([sg,1,1.]); w,e,sh=h(f'wrist.{S}'),h(f'lowerarm01.{S}'),h(f'upperarm01.{S}'); i,mi,pk=h(f'finger2-1.{S}'),h(f'finger3-1.{S}'),h(f'finger5-1.{S}')
        a=mi-w; k=pk-i; k1=np.array([.16*sg,0,-1.]); H=_fr(np.array(hand)*m,k1)@_fr(a,k).T; F1=np.array(fore)*m; U1=np.array(up)*m
        kr=H.T@k1; Rf=_fr(F1,k1)@_fr(w-e,k).T                       # przedramię z pełnym skrętem dłoni
        el=np.cross(e-sh,w-e); U=_fr(U1,np.cross(U1,F1))@_fr(e-sh,el).T; Rn=_fr(F1,np.cross(U1,F1))@_fr(w-e,el).T
        q=Matrix(Rn.tolist()).to_quaternion(); q2=Matrix(Rf.tolist()).to_quaternion(); mid=np.array(q.slerp(q2,.4).to_matrix())
        for b in (f'upperarm01.{S}',f'upperarm02.{S}'): P[b]=U
        P[f'lowerarm01.{S}']=mid; P[f'lowerarm02.{S}']=np.array(q.slerp(q2,.85).to_matrix()); P[f'wrist.{S}']=H
        n=np.cross(H@a,H@k); palm=np.array([-sg,0,0.]); s_=1 if np.cross(H@k,H@a)@palm>0 else -1
        for f in (2,3,4,5):
            t=0
            for j in (1,2,3):
                t+=curl[j-1]*(1+.12*(f-2)); P[f'finger{f}-{j}.{S}']=_ax(H@k,s_*t)@H
        for j,t in ((1,.10),(2,.22),(3,.34)): P[f'finger1-{j}.{S}']=_ax(H@k,s_*t)@H
    return P
def skin(v,w,G):
    M=np.einsum('vb,bij->vij',w,G); return np.einsum('vij,vj->vi',M[:,:3,:3],v)+M[:,:3,3]
def proxy(v,f):
    m,a=pack(f); r=a['refs'].reshape(-1,3); w=a['weights'].reshape(-1,3).astype(float); o=a['offsets'].reshape(-1,3).astype(float)
    s=np.array([abs(v[z[0]][k]-v[z[1]][k])/z[2] if z else 1 for k,z in enumerate(m.get('scale') or [None]*3)])
    p=np.einsum('vk,vki->vi',w,v[r])+o*s; q=np.einsum('vk,vkb->vb',w,W[r]); q=np.clip(q,0,None); q/=np.maximum(q.sum(1,keepdims=True),1e-9)
    n=a['faceSizes']; e=np.cumsum(n); st=e-n; faces=[list(a['faceVerts'][x:y]) for x,y in zip(st,e)]; fuv=[list(a['faceUVs'][x:y]) for x,y in zip(st,e)]
    return m,p,q,faces,fuv,a['uvs'].reshape(-1,2),a['deleteVerts']
def bl(v): return np.stack([v[:,0],-v[:,2],v[:,1]],1)*.1          # MH (dm, y w górę) -> Blender (m, z w górę); postać patrzy w -y
def mesh(name,v,faces,fuv,uv,mat,sub=0,smooth=True,parent=None):
    me=bpy.data.meshes.new(name); me.from_pydata(bl(v).tolist(),[],faces); u=me.uv_layers.new(); idx=np.array([i for f in fuv for i in f]); u.data.foreach_set('uv',uv[idx].astype(np.float32).ravel()); me.materials.append(mat); me.polygons.foreach_set('use_smooth',[smooth]*len(me.polygons)); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); o.parent=parent
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=0; s.render_levels=sub
    return o
def srgb(h): h=h.lstrip('#'); return tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in [int(h[i:i+2],16)/255 for i in (0,2,4)])+(1,)
def pmat(name,tex=None,normal=None,tint=None,alpha=False,r=.6,m=0,sss=0,mix='MULTIPLY',sheen=0,coat=0,sat=1,val=1,noise=0,nstr=1,spec=.5,wr=0,hmap=None):
    M=bpy.data.materials.new(name); M.use_nodes=True; N=M.node_tree.nodes; L=M.node_tree.links; P=N['Principled BSDF']; I=P.inputs; I['Roughness'].default_value=r; I['Metallic'].default_value=m; I['Coat Weight'].default_value=coat; I['Sheen Weight'].default_value=sheen; I['Specular IOR Level'].default_value=spec
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(1,.35,.2); I['Subsurface Scale'].default_value=.012
    out=None
    if tex:
        t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(A+'textures/'+tex,check_existing=True); out=t.outputs[0]
        if alpha: L.new(t.outputs[1],I['Alpha'])
        if sat!=1 or val!=1: h=N.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; h.inputs['Value'].default_value=val; L.new(out,h.inputs['Color']); out=h.outputs[0]
    if tint:
        if out: x=N.new('ShaderNodeMixRGB'); x.blend_type=mix; x.inputs[0].default_value=1; x.inputs[2].default_value=srgb(tint); L.new(out,x.inputs[1]); out=x.outputs[0]
        else: I['Base Color'].default_value=srgb(tint)
    if out: L.new(out,I['Base Color'])
    last=None
    if normal:
        t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(A+'textures/'+normal,check_existing=True); t.image.colorspace_settings.name='Non-Color'; q=N.new('ShaderNodeNormalMap'); q.inputs['Strength'].default_value=nstr; L.new(t.outputs[0],q.inputs['Color']); last=q.outputs[0]
    if wr or hmap:
        if hmap: t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(A+'textures/'+hmap,check_existing=True); t.image.colorspace_settings.name='Non-Color'; ho=t.outputs[0]
        else:
            tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.55); mp.inputs['Rotation'].default_value=(.3,.5,.2); L.new(tc.outputs['Object'],mp.inputs[0]); t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=9; t.inputs['Detail'].default_value=3; t.inputs['Distortion'].default_value=1.1; L.new(mp.outputs[0],t.inputs[0]); ho=t.outputs[0]
        b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.30 if hmap else .8*wr; b.inputs['Distance'].default_value=.0022 if hmap else .035; L.new(ho,b.inputs['Height'])
        if last: L.new(last,b.inputs['Normal'])
        last=b.outputs[0]
    if noise:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=noise; n.inputs['Detail'].default_value=6; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],n.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.25; b.inputs['Distance'].default_value=.002; L.new(n.outputs[0],b.inputs['Height']);
        if last: L.new(last,b.inputs['Normal'])
        last=b.outputs[0]
    if last: L.new(last,I['Normal'])
    return M
def cat(kind,i): return next(x for x in CAT[kind] if x['id']==i)
def surf(kind,i,**k):
    m=cat(kind,i)['material']; d=dict(tex=m.get('diffuse'),normal=m.get('normal'),alpha=m['alpha']!='opaque',r=m['roughness']); d.update(k); return pmat(i,**d)
REL={'shoulder01.L':(0,0,-6),'shoulder01.R':(0,0,6),'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42),'lowerarm01.L':(-16,0,-4),'lowerarm01.R':(-16,0,4),'lowerarm02.L':(0,50,0),'lowerarm02.R':(0,-50,0),'finger2-1.L':(12,0,-12),'finger3-1.L':(12,0,-14),'finger4-1.L':(12,0,-16),'finger5-1.L':(12,0,-18),'finger2-1.R':(12,0,12),'finger3-1.R':(12,0,14),'finger4-1.R':(12,0,16),'finger5-1.R':(12,0,18)}
def coatskirt(v,length=.52,flare=1.16,front=.0):
    """dół płaszcza: rura od talii do kolan, zważona biodrami i udami"""
    hip=v[J['root____head']].mean(0); kn=v[J['lowerleg01.L____head']].mean(0); up=v[J['upperleg01.L____head']].mean(0); vb=v[:NB]; top=hip[1]+1.35; bot=kn[1]-(hip[1]-kn[1])*(length-.5); n=40; k=16; P=[];Q=[]
    tor=np.abs(vb[:,0])<2.6
    def ring(y):
        s=vb[(np.abs(vb[:,1]-y)<.22)&tor]; return (np.abs(s[:,0]).max(),s[:,2].max(),s[:,2].min())
    r0=ring(top); rh=ring(up[1]+.2)
    for j in range(k+1):
        t=j/k; y=top+(bot-top)*t; a=min(1,t*2.6); s=1+(flare-1)*t; rx=(r0[0]*(1-a)+rh[0]*a)*s+.30; zf=(r0[1]*(1-a)+rh[1]*a)*s+.34; zb=(r0[2]*(1-a)+rh[2]*a)*s-.24-.12*math.sin(math.pi*min(1,t*1.6))
        for i in range(n+1):
            th=math.pi/2+.0+2*math.pi*i/n; c,sn=math.cos(th),math.sin(th); fold=1+.035*t*math.sin(th*7+1)+.02*t*math.sin(th*13); x=rx*c*fold; z=((zf-zb)/2*sn)*fold+(zf+zb)/2
            if i==0: x+=.5+.25*t; z+=.10
            if i==n: x-=.05
            P.append((x,y,z)); w=np.zeros(len(BONES)); lg=max(0,min(1,(t-.12)*1.5)); l=.5+.5*math.tanh(x*.9); w[BI['root']]=1-lg*.92; w[BI['upperleg01.L']]=lg*.92*l; w[BI['upperleg01.R']]=lg*.92*(1-l); Q.append(w)
    F=[[j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1] for j in range(k) for i in range(n)]; uv=np.array([(i/n*2,j/k) for j in range(k+1) for i in range(n+1)]); return np.array(P),np.array(Q),F,uv
def collar(v,h=.62,open_=.9,out=.16):
    """postawiony kołnierz"""
    nk=v[J['neck01____head']].mean(0); n=30; k=5; P=[];
    for j in range(k+1):
        t=j/k
        for i in range(n+1):
            a=-math.pi/2+(i/n-.5)*(2*math.pi-open_); lift=.35*max(0,math.sin(a)); r=.74+out*t+.10*t*t; P.append((nk[0]+r*1.06*math.cos(a)*(1+.12*t),nk[1]-.22+h*t*(1-.35*max(0,math.sin(a)))-lift*.6,nk[2]+.12+r*.98*math.sin(a)+.18*max(0,math.sin(a))))
    P=np.array(P); Q=np.zeros((len(P),len(BONES))); Q[:,BI['spine01']]=.7; Q[:,BI['neck01']]=.3; F=[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(k) for i in range(n)]; return P,Q,F,np.array([(i/n,j/k*.3) for j in range(k+1) for i in range(n+1)])
class Human:
    def __init__(s,sex='male',skin_='middleage_caucasian_male',bare=False,hair=None,haircol=None,brows='eyebrow001',browcol=None,outfit=None,ocol=None,shoes='shoes02',hat=None,hatcol=None,eyes='grey',coat=None,coatlen=.52,collar_=None,extra={},skinsat=1,skinval=1,ohide=1,osurf={},skintex=None,**mac):
        s.v=body(sex,extra=extra,**mac); s.parts=[]; s.hidden=set(); s.v[:,1]-=s.v[:NB,1].min()
        def add(kind,i,sub=0,**k):
            f=cat(kind,i)['file']; m,p,q,fc,fu,uv,dl=proxy(s.v,f); s.hidden|=set(dl.tolist()); s.parts.append([i,p,q,fc,fu,uv,surf(kind,i,**k),sub])
        if outfit: add('outfits',outfit,1,**({'tint':ocol} if ocol else {}),**osurf)
        if shoes: add('shoes',shoes)
        if hair:
            k={} if not haircol else dict(tex=cat('hair',hair)['material'].get('dye') or cat('hair',hair)['material']['diffuse'],tint=haircol)
            add('hair',hair,0,**k)
        if brows: add('eyebrows',brows,0,**(dict(tint=browcol) if browcol else {}))
        add('eyelashes','eyelashes01')
        m,p,q,fc,fu,uv,dl=proxy(s.v,CAT['eyeMesh']); s.parts.append(['eyes',p,q,fc,fu,uv,pmat('eyes',tex=cat('eyes',eyes)['material']['diffuse'],r=.05,coat=1,alpha=True),1])
        if hat:
            m,p,q,*_=proxy(s.v,cat('hats',hat)['file']); y0=p[:,1].min(); lo=p[p[:,1]<y0+.35]; c=(lo.max(0)+lo.min(0))/2; rx=(lo[:,0].max()-lo[:,0].min())/2; rz=(lo[:,2].max()-lo[:,2].min())/2; P=[];n=48
            for j in range(9):
                t=j/8
                for i in range(n+1):
                    a=2*math.pi*i/n; fr=max(0,math.sin(a)); bk=max(0,-math.sin(a)); sd=abs(math.cos(a)); r=.86+t*(.36+.12*fr); P.append((c[0]+rx*r*math.cos(a),y0+.22-.30*t*fr*fr+.07*t*t*sd*sd+.12*t*t*bk-.06*math.sin(t*math.pi),c[2]+rz*r*math.sin(a)))
            P=np.array(P); Q=np.zeros((len(P),len(BONES))); Q[:,BI['head']]=1; F=[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(8) for i in range(n)]; s.parts.append(['skirt',P,Q,F,F,np.zeros((len(P),2)),pmat('brim',tint=hatcol,r=.85,sheen=.3,val=1),1])
        if hat: add('hats',hat,1,**(dict(tint=hatcol) if hatcol else {}))
        if coat:
            cm=pmat('coat',tint=coat,r=.86,sheen=.12,noise=500,wr=.8);
            P,Q,F,uv=coatskirt(s.v,coatlen); s.parts.append(['skirt',P,Q,F,F,uv,cm,1]); s.cm=cm; n1=41; R0=P[:n1]; c=R0.mean(0); BP=[];BQ=[]
            for y,k in ((.30,1.0),(.27,1.035),(-.22,1.035),(-.25,1.0)):
                for j in range(n1): q=R0[j].copy(); q[0]=c[0]+(q[0]-c[0])*k; q[2]=c[2]+(q[2]-c[2])*k; q[1]+=y; BP.append(q); BQ.append(Q[j])
            BF=[[a*n1+b,(a+1)*n1+b,(a+1)*n1+b+1,a*n1+b+1] for a in range(3) for b in range(n1-1)]; BP=np.array(BP); s.parts.append(['skirt',BP,np.array(BQ),BF,BF,np.zeros((len(BP),2)),pmat('belt',tint='#4f463a',r=.8),1])
            bk=[[c[0]+x,R0[0][1]+y,R0[:,2].max()+z] for z in (.02,.14) for x,y in ((-.2,-.24),(.2,-.24),(.2,.29),(-.2,.29))]; Fk=[[0,1,2,3],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]; s.parts.append(['buckle',np.array(bk),np.array([Q[0]]*8),Fk,Fk,np.zeros((8,2)),pmat('buckle',tint='#2a1d14',r=.35),0])
        if collar_:
            P,Q,F,uv=collar(s.v,**(collar_ if isinstance(collar_,dict) else {})); s.parts.append(['collar',P,Q,F,F,uv,pmat('collar',tint=coat or '#333333',r=.8,sheen=.25,noise=260),1])
        f=cat('skins',skin_)['material']; s.skin=pmat('skin',tex=f['bare'] if bare else f['diffuse'],r=.48,sss=.12,sat=skinsat,val=skinval,noise=700)
        
        if skintex: s.skin=pmat('skin',tex=skintex+'.png',hmap=skintex+'_h.png',r=.43,sss=.10,spec=.42)
        elif os.path.exists(A+'textures/h_'+f['diffuse'].replace('.jpg','.png')): s.skin=pmat('skin',tex=f['diffuse'],hmap='h_'+f['diffuse'].replace('.jpg','.png'),r=.45,sss=.10,sat=skinsat*.9,val=skinval,spec=.4)
        s.sex=sex; s.ak=dict(up=(.27,-1,-.03),fore=(.10,-1,.17)) if sex=='female' else {}
    def faces(s): keep=[k for k,f in enumerate(FV) if max(f)<NB and not any(int(i) in s.hidden for i in f)]; return FV[keep].tolist(),FU[keep].tolist()
    def build(s,pose={},loc=(0,0,0),rot=0,sub=1,rel=True,scale=1):
        e=bpy.data.objects.new('h',None); bpy.context.collection.objects.link(e); e.location=loc; e.rotation_euler=(0,0,rot); e.scale=(scale,)*3; P={**(arms(s.v,**s.ak) if rel else {}),**pose}; G=pose_mats(s.v,P)
        fv,fu=s.faces(); s.obs=[mesh('body',skin(s.v,W,G)[:NB],fv,fu,UV,s.skin,sub,parent=e)]
        for i,p,q,fc,fuv,uv,mt,sb in s.parts:
            o=mesh(i,skin(p,q,G),fc,fuv,uv,mt,sb and sub,parent=e); s.obs.append(o)
            if i.startswith('hat'): q_=o.modifiers.new('w','WELD'); q_.merge_threshold=.0004; o.modifiers.move(len(o.modifiers)-1,0)
            if i in('skirt','collar','hat'): d=o.modifiers.new('t','SOLIDIFY'); d.thickness=.014 if i=='collar' else .006; d.offset=0
        s.G=G; s.e=e; return e
    def joint(s,name,end='head'): p=s.v[J[f'{name}____{end}']].mean(0); q=s.G[BI[name]]@np.append(p,1); w=bl(q[None,:3])[0]; return s.e.matrix_world@Vector(w)
