# ujęcia czołówki: te same wnętrza co w grze, kamera perspektywiczna, obraz + głębia
import os
import sys; from iso import *
from h2 import *
import r_ulica, r_schody, r_biuro, r_lab
def cam3(loc,to,lens,fs=0,foc=None):
    s=bpy.context.scene; d=bpy.data.cameras.new('c'); d.lens=lens; d.clip_end=2000; d.clip_start=.2; o=bpy.data.objects.new('c',d); s.collection.objects.link(o); s.camera=o; o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if fs: d.dof.use_dof=True; d.dof.aperture_fstop=fs; d.dof.focus_distance=(Vector(foc or to)-Vector(loc)).length
def off(keep):
    for o in list(bpy.context.scene.objects):
        if o.type=='LIGHT' and not keep(o): bpy.data.objects.remove(o)
def dim(k,skip=()):
    for M in bpy.data.materials:
        if M.use_nodes and 'Principled BSDF' in M.node_tree.nodes:
            e=M.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
            if not any(tuple(round(x,2) for x in M.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value[:3])==tuple(round(x,2) for x in srgb(c)[:3]) for c in skip): e.default_value*=k
def swiec(c,k):
    # zmienia moc świecących rzeczy o danym kolorze
    t=tuple(round(x,2) for x in srgb(c)[:3])
    for M in bpy.data.materials:
        if M.use_nodes and 'Principled BSDF' in M.node_tree.nodes:
            I=M.node_tree.nodes['Principled BSDF'].inputs
            if tuple(round(x,2) for x in I['Emission Color'].default_value[:3])==t: I['Emission Strength'].default_value*=k
def szklo(c='#9fe8f0',mn=.03,mx=.5):
    # cienkie szkło bez załamań: widać postać w środku, a brzegi łapią światło
    M=bpy.data.materials.new('szklo'); M.use_nodes=True; N=M.node_tree.nodes; L=M.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); x=N.new('ShaderNodeMixShader'); t=N.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.86,.96,.97,1); g=N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.14; g.inputs[0].default_value=srgb(c); w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.35; r=N.new('ShaderNodeMapRange'); r.inputs[3].default_value=mn; r.inputs[4].default_value=mx; L.new(w.outputs['Facing'],r.inputs[0]); L.new(r.outputs[0],x.inputs[0]); L.new(t.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0]); return M
def srodek(o): P=[o.matrix_world@Vector(c) for c in o.bound_box]; return [sum(p[i] for p in P)/8 for i in range(3)]
def szyba_budki():
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        if o.type=='MESH' and abs(o.dimensions.x-.15)<.02 and abs(srodek(o)[0]+4.9)<.1: o.data.materials.clear(); o.data.materials.append(szklo('#cfe8ff',.03,.3))
def lampa(loc,to,e,c,s,sy=None): return al(loc,to,e,c,s,sy,exp=0)
def only(h,keep):
    for o in h.obs:
        if not any(o.name.startswith(k) for k in keep): o.hide_render=True
def kapelusz(loc,rot):
    from cast import cast; h=cast('tomasz'); e=h.build({},(0,0,0),0,1,scale=10); only(h,('hat',)); z=max(max((o.matrix_world@v.co).z for v in o.data.vertices) for o in h.obs if o.name.startswith('hat')); bpy.context.view_layer.update(); p=bpy.data.objects.new('kp',None); bpy.context.collection.objects.link(p); p.location=loc; p.rotation_euler=rot; e.parent=p; hz=[v.co.z*10 for o in h.obs if o.name.startswith('hat') for v in o.data.vertices]; hy=[v.co.y*10 for o in h.obs if o.name.startswith('hat') for v in o.data.vertices]; e.location=(0,-(min(hy)+max(hy))/2,-min(hz)); return p
def sluchawka(h):
    a=wpoint(h,'Bip01 R Hand'); g=wpoint(h,'Bip01 R Finger2'); hd=wpoint(h,'Bip01 Head'); hd=hd+Vector((0,0,.7)); c=a*.35+g*.65; ax=(Vector((0,0,1))*.8+(hd-c).normalized()*.1).normalized(); m=mat('#0b0b0c',.35)
    for q,r,l in((0,.13,1.7),(.85,.27,.34),(-.85,.27,.34)): bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=l,location=c+ax*q,rotation=ax.to_track_quat('Z','Y').to_euler()); bpy.context.object.data.materials.append(m)
def budka():
    r_ulica.f(); swiec('#ffe6a0',.22); [bpy.data.objects.remove(o) for o in list(bpy.context.scene.objects) if o.type=='LIGHT' and o.data.type=='POINT' and (o.location-Vector((-2,24,17))).length<1]
    szyba_budki(); h=human2('tomasz','m_cell_phone_talk_01',637,(-1.9,24.2,1.2),pi*.2,lambda a,P:(aim(a,P,'Bip01 L UpperArm','Bip01 L Forearm',(.30,.16,-.94)),aim(a,P,'Bip01 L Forearm','Bip01 L Hand',(-.50,-.80,-.10)),aim(a,P,'Bip01 L Hand','Bip01 L Finger2',(-.86,-.42,-.28))),sc=9.3); sluchawka(h)
    lampa((-2,21.6,20),(-2,25,6),1500,'#ffdc9a',2.4); lampa((6,12,17),(-2,24,15),2600,'#ffcf9a',2); lampa((-14,8,22),(-2,24,12),3600,'#7fc4ff',3); cam3((8.5,-9,7.2),(-4.6,26,13.2),33); return .034,'#23404a',1.05,('#2a6a78',95,.55)
def klatka(d=0):
    r_schody.f(); human2('halski','m_idle_neutral_01',30,(15.5,26.6,H5_),-1.35,lambda a,P:turn(a,P,'Bip01 Head',(1,0,0),14)); 
    if not d: human2('tomasz','m_walk_slow_01',8,(.6,27.2,HM_+8*1.214+1.2),1.75,lambda a,P:turn(a,P,'Bip01 Head',(1,0,0),-10))
    if d: off(lambda o:o.data.type=='AREA' and o.data.energy>60000); dim(.0,('#2a86b0',)); lampa((-20,33,40),(-6,26,16),9000,'#4ab8f0',9,12)
    (lampa((24,14,46),(15.5,26.6,46),1300,'#ffb8a8',4),lampa((-8,12,34),(.6,27,34),2200,'#a8d8ff',5),lampa((4,10,30),(8,28,38),1800,'#9ac8d8',8)) if not d else lampa((-6,20,44),(15.5,26.6,46),900,'#4ab8f0',4)
    cam3((-3,-13,12),(4.5,30,37.5),30); return (.004,'#1a3a58',1.15,('#1c5a80',90,.5)) if d else (.03,'#23404a',.95,('#1c7a68',110,.35))
def kreda():
    r_schody.f(); [setattr(o,'hide_render',True) for o in bpy.context.scene.objects if o.type=='CURVE']
    kapelusz((-16.1,34.9,17.35),(.1,-.16,.7)); off(lambda o:o.data.type=='AREA' and o.data.energy>60000); lampa((-10,14,40),(-20,29,17),4200,'#dfe9ff',1); cam3((-14.6,17.4,33),(-21.6,28.6,17),25); return .012,'#23404a',.9,('#1c5a80',60,.3)
def biuro(): r_biuro.f(); human2('tomasz','m_idle_neutral_01',0,(-1.6,21.8,0),pi*1.1); [setattr(o,'hide_render',True) for o in bpy.context.scene.objects if o.parent and o.parent.name.startswith('ch') and o.parent.location.y<1]; lampa((-10,27,22),(-1.6,21.8,14),1500,'#7fd0ff',3); lampa((7,15,15),(-1.6,21.8,13),900,'#ffcf8a',2.5); [bpy.data.objects.remove(o) for o in list(bpy.context.scene.objects) if o.type=='LIGHT' and o.data.energy>15000 and o.location.y<0]; lampa((13,31,20),(6,-4,4),30000,'#46c6e0',12,9); cam3((-1.5,-17,10.4),(-.6,24,13.4),29); return .012,'#23404a',1.1,('#1a7a90',80,.5)
def miasto():
    r_ulica.f(); human2('tomasz','m_walk_slow_01',8,(-19,18.6,1.2),-pi/2+.1)
    random.seed(4); N=mat('#33505e',.85,emit=.02)
    bpy.context.view_layer.update(); [setattr(o,'hide_render',True) for o in bpy.context.scene.objects if o.type in('MESH','CURVE') and -6<(c:=srodek(o))[0]<2 and 21<c[1]<29.5 and max(o.dimensions)<24]
    for i in range(16):
        w,d,h=R(14,26),R(12,22),R(34,95); x,y=-78-R(0,60)-i%3*18,-70+i*7.4; box(w,d,h,(x,y,h/2-2),N,bev=0)
        for k in range(int(h/4.3)):
            for j in range(int(d/2.5)):
                if random.random()<.34+.25*(i%4==0): nx(box(.2,1.1,1.7,(x+w/2+.15,y-d/2+1.6+j*2.4,3+k*4.2),emat(random.choice(['#ffc87a','#ffc87a','#7adfff','#ff9a5a']),R(.3,1.7)),bev=0))
    lampa((-30,-60,80),(-90,-10,40),90000,'#3a9ab8',50); lampa((-60,-90,70),(-120,-30,40),60000,'#6a4a9a',40); lampa((-6,29,20),(-19,19,9),2600,'#ffb45a',3); lampa((-34,6,26),(-19,18.6,14),3800,'#7fd8ff',4); lampa((2,6,14),(-19,18.6,10),1500,'#ffd0a0',4)
    cam3((14.5,2.5,5.4),(-46,24.5,17.5),31); return .03,'#23505a',1.0,('#3a8a9a',130,.75)
def tuby():
    r_lab.f(); bpy.context.view_layer.update()
    for o in list(bpy.context.scene.objects): # stare tuby z gry są za ciasne na zbliżenie, więc tu stają większe
        if o.type in('MESH','CURVE'):
            P=[o.matrix_world@Vector(c) for c in o.bound_box]; x=[p.x for p in P]; y=[p.y for p in P]; z=[p.z for p in P]
            if min(x)>-47 and max(x)<-17 and min(y)>20 and max(y)<30: o.hide_render=True
            elif max(x)<4 and min(y)>-15.5 and max(y)<15.5 and min(z)>-.5: o.hide_render=True # szafy i fotel zasłaniały boczne tuby
            elif max(x)<-49.5 and max(o.dimensions)<30: o.hide_render=True
            elif min(y)>31.5 and max(x)-min(x)<1.2 and max(x)<-8: o.hide_render=True
        elif o.type=='LIGHT' and o.data.type=='POINT' and o.location.y>20 and o.location.x<-15: bpy.data.objects.remove(o)
    for o in bpy.context.scene.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('n_pam'): o.location=(-30,32.6,29.9); o.scale=(.84,.84,1)
    st=mat('#1c2a30',.25,.7); g=szklo(); gum=mat('#0a1114',.6)
    for i,x in enumerate((-46,-30,-14)):
        cyl(6.6,1.4,(x,25,.7),st,bev=.25,n=64); cyl(6,1,(x,25,1.8),gum,bev=.15,n=64); cyl(6.6,2.2,(x,25,24),st,bev=.3,n=64); cyl(5.4,.7,(x,25,25.4),gum,bev=.1,n=64); lathe([(5.6,2.2),(5.6,23)],g,(x,25,0),n=96)
        neon([(x+5.75*cos(a),25+5.75*sin(a),2.4) for a in np.linspace(0,2*pi,64)],'#36e8ff',12,.13); neon([(x+5.75*cos(a),25+5.75*sin(a),22.7) for a in np.linspace(0,2*pi,64)],'#36e8ff',7,.1)
        for q in(-1,1): tube([(x+q*4.4,29.6,2),(x+q*4.4,29.6,23)],.25,st,res=1)
        human2('marek','m_idle_neutral_01',30,(x,25,3.6),(.14,.0,-.14)[i],lambda a,P:turn(a,P,'Bip01 Head',(1,0,0),12),sc=9.2)
        lampa((x,23.6,22.4),(x,25,4),(900,2600,900)[i],'#a8f0ff',3.2); lampa((x,20.2,2.6),(x,25,13),(260,700,260)[i],'#46d8ff',2.6); lampa((x+3,31,14),(x,25,14),(500,900,500)[i],'#4ae0ff',4,16)
        random.seed(i); b=mat('#c8f8ff',.05,emit=.25); [ball(R(.05,.13),(x+4.6*cos(t:=R(0,6.28))*(k:=R(.72,1)),25+4.6*sin(t)*k,R(3,22)),b) for _ in range(26)]
    lampa((-30,-6,24),(-30,25,14),5200,'#b8f4ff',5); lampa((-70,10,20),(-46,25,12),1800,'#ff5ab0',6); lampa((8,8,18),(-14,25,12),2600,'#ff5ab0',5)
    cam3((-30,-28,16.6),(-30,27,15.6),25); return .012,'#1a4450',.8,('#1c6a80',95,.42)
KAT=os.environ.get('KAT','/tmp/mh/film/'); H5_=34; HM_=17
def zdjecie(n,q,spp,w,c,ev,fog,th=4,res=(1600,900)):
    s=bpy.context.scene; world(w,c); r=s.render; r.engine='CYCLES'; y=s.cycles; y.samples=spp; y.use_adaptive_sampling=True; y.adaptive_threshold=.03; y.use_denoising=True; y.max_bounces=5; y.sample_clamp_indirect=4; y.sample_clamp_direct=14; r.threads_mode='FIXED'; r.threads=th; r.resolution_x,r.resolution_y=res; r.resolution_percentage=int(q*100)
    vl=bpy.context.view_layer; vl.use_pass_z=True; s.use_nodes=True; nt=s.node_tree; nt.nodes.clear(); rl=nt.nodes.new('CompositorNodeRLayers'); fo=nt.nodes.new('CompositorNodeOutputFile'); fo.base_path=KAT; fo.format.file_format='OPEN_EXR'; fo.format.color_depth='16'; fo.file_slots.clear()
    for a,b in(('Image',n+'_i_'),('Depth',n+'_z_')): fo.file_slots.new(b); nt.links.new(rl.outputs[a],fo.inputs[b])
    nt.links.new(rl.outputs[0],nt.nodes.new('CompositorNodeComposite').inputs[0]); t=time.time(); s.frame_set(1); bpy.ops.render.render()
    def rd(k): im=bpy.data.images.load(f'{KAT}{n}_{k}_0001.exr',check_existing=False); im.colorspace_settings.name='Linear Rec.709' if k=='i' else 'Non-Color'; w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); return a.reshape(h,w,4)[::-1,:,:3].copy()
    I=rd('i'); Z=np.clip(rd('z')[...,0],1,400); h,w=Z.shape; k=w/1600; fc,fd,fa=fog; nz=cv2.resize(np.random.default_rng(3).random((9,16)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); f=((1-np.exp(-Z/fd))*fa*(.6+.8*nz))[...,None]; blur=cv2.GaussianBlur(np.clip(I,0,6),(0,0),70*k)
    I=I*(1-f*.5)+f*(np.array(srgb(fc)[:3],np.float32)*.10+blur*.55); hi=np.clip(I-.8,0,12)
    for sg,g in((2,.28),(8,.16),(26,.11),(70,.07)): I=I+cv2.GaussianBlur(hi,(0,0),sg*k)*g
    out=bpy.data.images.new('o',w,h,float_buffer=True); a=np.ones((h,w,4),np.float32); a[...,:3]=I; out.colorspace_settings.name='Linear Rec.709'; out.pixels.foreach_set(a[::-1].ravel()); s.use_nodes=False; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=ev; s.render.image_settings.file_format='PNG'; out.save_render(f'{KAT}{n}.png',scene=s)
    d=1/Z; lo,hi_=np.percentile(d,1),np.percentile(d,99.5); d=np.clip((d-lo)/(hi_-lo),0,1); d=cv2.dilate(d,np.ones((5,5))); d=cv2.GaussianBlur(d,(0,0),2.5*k+.5); cv2.imwrite(f'{KAT}{n}_z.png',(d*255).astype(np.uint8)); print('OK',n,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    n=sys.argv[1]; a={'budka':budka,'klatka':klatka,'ciemno':lambda:klatka(1),'kreda':kreda,'biuro':biuro,'miasto':miasto,'tuby':tuby}[n](); zdjecie(n,float(sys.argv[2]),int(sys.argv[3]),*a,th=int(sys.argv[4]) if len(sys.argv)>4 else 4)
