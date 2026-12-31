# eksport postaci: kości uproszczone, kolory wierzchołków, ~4500 punktów
import sys; sys.path.insert(0,'/tmp/mh')
from cast import *
KEEP={'root':None,'spine03':'root','spine01':'spine03','neck01':'spine01','head':'neck01'}
for q in 'LR': KEEP.update({f'upperarm01.{q}':'spine01',f'lowerarm01.{q}':f'upperarm01.{q}',f'wrist.{q}':f'lowerarm01.{q}',f'upperleg01.{q}':'root',f'lowerleg01.{q}':f'upperleg01.{q}',f'foot.{q}':f'lowerleg01.{q}'})
K=list(KEEP); 
def anc(b):
    while b not in KEEP: b=BONES[BI[b]]['parent']
    return b
RM=np.zeros((len(BONES),len(K)))
for b in BONES: RM[BI[b['name']],K.index(anc(b['name']) if b['name']!='root' else 'root')]=1
def tcol(mat,uv):
    N=mat.node_tree.nodes; im=None; hsv=(1,1); tint=np.ones(3); I=N['Principled BSDF'].inputs
    for n in N:
        if n.type=='TEX_IMAGE' and n.image.colorspace_settings.name!='Non-Color': im=n.image
        if n.type=='HUE_SAT': hsv=(n.inputs['Saturation'].default_value,n.inputs['Value'].default_value)
        if n.type=='MIX_RGB': tint=np.array(n.inputs[2].default_value[:3])
    if im is None: return np.tile(np.array(I['Base Color'].default_value[:3]),(len(uv),1)),np.ones(len(uv))
    w,h=im.size; k=max(1,w//256); a=np.array(im.pixels[:],np.float32).reshape(h,w,-1)[:h//k*k,:w//k*k]; ch=a.shape[2]; a=a.reshape(h//k,k,w//k,k,ch).mean((1,3)); h,w=a.shape[:2]
    x=np.clip((uv[:,0]%1)*w,0,w-1).astype(int); y=np.clip((uv[:,1]%1)*h,0,h-1).astype(int); c=a[y,x]; al=c[:,3] if ch>3 else np.ones(len(c)); c=c[:,:3]; c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); g=c.mean(1,keepdims=True); c=(g+(c-g)*hsv[0])*hsv[1]*tint; return np.clip(c,0,1),al
import struct
for n in sys.argv[1].split(','):
    bpy.ops.wm.read_factory_settings(use_empty=True); h=cast(n); G=pose_mats(h.v,arms(h.v,**h.ak)); fv,fu=h.faces(); V=[];Qs=[];F=[];C=[]; o=0
    for nm,p,q,fc,fuv,uv,mt,sb in [['body',h.v[:NB],W[:NB],fv,fu,UV,h.skin,1]]+h.parts:
        if nm.startswith(('eyebrow','eyelash')): continue
        p2=bl(skin(p,q,G))*10; vu=np.zeros(len(p),int); 
        for f,u in zip(fc,fuv): vu[list(f)]=list(u)
        c,al=tcol(mt,uv[vu]); used=np.zeros(len(p),bool)
        for f in fc: used[list(f)]=1
        if nm.startswith(('short','toigo_inv','rehman')) : c=c*.9
        ren=np.cumsum(used)-1; V.append(p2[used]); Qs.append((q@RM)[used]); C.append(c[used]); F+=[[int(ren[i])+o for i in f] for f in fc]; o+=int(used.sum())
    V=np.concatenate(V); Qs=np.concatenate(Qs); C=np.concatenate(C)
    me=bpy.data.meshes.new('m'); me.from_pydata(V.tolist(),[],F); ob=bpy.data.objects.new('m',me); bpy.context.collection.objects.link(ob); at=me.attributes.new('c','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.c_[C,np.ones(len(C))].astype(np.float32).ravel())
    for i,k in enumerate(K):
        g=ob.vertex_groups.new(name=k)
        for j in np.nonzero(Qs[:,i]>.02)[0]: g.add([int(j)],float(Qs[j,i]),'REPLACE')
    d=ob.modifiers.new('d','DECIMATE'); d.ratio=min(1,5200/len(V)); d.use_collapse_triangulate=True
    ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); m2=bpy.data.meshes.new_from_object(ev,preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get()); nv=len(m2.vertices); P=np.empty(nv*3); m2.vertices.foreach_get('co',P); P=P.reshape(-1,3); c=np.empty(nv*4,np.float32); m2.attributes['c'].data.foreach_get('color',c); c=c.reshape(-1,4)[:,:3]; m2.calc_loop_triangles(); T=np.empty(len(m2.loop_triangles)*3,int); m2.loop_triangles.foreach_get('vertices',T)
    si=np.zeros((nv,4),np.uint8); sw=np.zeros((nv,4),np.uint8)
    for v in m2.vertices:
        g=sorted(((x.weight,x.group) for x in v.groups),reverse=True)[:4]; t=sum(a for a,_ in g) or 1
        for i,(a,b) in enumerate(g): si[v.index,i]=b; sw[v.index,i]=round(a/t*255)
    lo,hi=P.min(0),P.max(0); s8=np.clip(np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)*255,0,255).astype(np.uint8)
    J3=[]
    for k in K: q=G[BI[k]]@np.append(h.v[J[k+'____head']].mean(0),1); J3.append((bl(q[None,:3])[0]*10).round(3).tolist())
    open(f'/tmp/mh/rooms/ch_{n}.bin','wb').write(np.round((P-lo)/(hi-lo)*65535).astype('<u2').tobytes()+T.astype('<u2').tobytes()+si.tobytes()+sw.tobytes()+s8.tobytes()); json.dump(dict(nv=nv,nf=len(T),lo=lo.tolist(),hi=hi.tolist(),bones=K,par=[KEEP[k] for k in K],j=J3),open(f'/tmp/mh/rooms/ch_{n}.json','w')); print('OK',n,len(V),nv,len(T)//3,hi.round(1),flush=True)
