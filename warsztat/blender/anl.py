from rb import *
bpy.ops.wm.read_factory_settings(use_empty=True)
for n in sys.argv[1:]:
    a0=set(bpy.data.objects); a,L=anim(n); f0,f1=map(int,a.animation_data.action.frame_range); s=bpy.context.scene; p=[]
    b=[x for x in a.pose.bones if x.name in('Bip01 Pelvis','Bip01 L Foot','Bip01 R Foot','Bip01 R Hand','Bip01 L Hand','Bip01 Head')]
    for f in range(f0,f1+1,max(1,(f1-f0)//6)): s.frame_set(f); p.append([f]+[tuple(round(c,2) for c in (a.matrix_world@x.matrix).translation) for x in b])
    print('##',n,f0,f1,[x.name[6:] for x in b])
    for q in p: print(q)
    for o in set(bpy.data.objects)-a0: bpy.data.objects.remove(o)
