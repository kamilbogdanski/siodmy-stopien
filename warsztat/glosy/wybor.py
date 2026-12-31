# najlepsze podejście do każdej kwestii: zgodność z tekstem, potem naturalne tempo
import glob,os,shutil,sys
z=open('/tmp/zle0.txt').read().split(); D={}
for g in ['cb']+[f'alt{i}' for i in range(1,8)]:
    for f in glob.glob(f'/root/{g}/spr/*'):
        r=open(f).read().rstrip('\n').split('\t')
        if r[1] in z: 
            d,t=float(r[3]),r[4]; o=.35+len(t)/14.5; v=len(t)/d
            k=float(r[0])-(.15 if (len(t)>25 and (v>21 or v<7)) or (len(t)<=25 and d>o*2.2+.8) else 0)
            D.setdefault(r[1],[]).append((k,-abs(d-o)/o,g,r))
b=[];os.makedirs('/root/koniec',exist_ok=True)
for k,v in D.items():
    m=max(v); 
    if m[0]<.9: b.append((m[0],k,m[2],m[3][2],m[3][3],m[3][4][:60],m[3][5][:60] if len(m[3])>5 else ''))
    if len(sys.argv)>1: shutil.copy(f'/root/{m[2]}/{k}.mp3',f'/root/koniec/{k}.mp3')
b.sort(); print(len(D),len(b)); [print(*x) for x in b]; open('/tmp/zle.txt','w').write(' '.join(x[1] for x in b))
