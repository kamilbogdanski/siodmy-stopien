# logo „Siódmy stopień”: własne litery o stałej grubości kreski; STOPIEŃ to siedem rosnących stopni
import subprocess,json
def lit(c,x,y,w,h,s):
    """ścieżka po osi kreski; x,y to lewy dolny róg litery, w,h wymiary zewnętrzne, s grubość"""
    a,b,t,d=x+s/2,x+w-s/2,y-h+s/2,y-s/2; m=(t+d)/2; r=min((b-a)/2,(d-t)/4,w*.36); R=f'A{r:.1f} {r:.1f} 0 0 '
    n=lambda *p:' '.join(q if isinstance(q,str) else f'{q:.1f}' for q in p)
    return {
    'S':n('M',x+w-s*.12,t,'H',a+r,R+'0',a,t+r,'V',m-r,R+'0',a+r,m,'H',b-r,R+'1',b,m+r,'V',d-r,R+'1',b-r,d,'H',x+s*.12),
    'T':n('M',x,t,'H',x+w,'M',(a+b)/2,t,'V',y),
    'O':n('M',a,t+r,R+'1',a+r,t,'H',b-r,R+'1',b,t+r,'V',d-r,R+'1',b-r,d,'H',a+r,R+'1',a,d-r,'Z'),
    'P':n('M',a,y,'V',t,'H',b-r,R+'1',b,t+r,'V',t+(d-t)*.56-r,R+'1',b-r,t+(d-t)*.56,'H',a),
    'I':n('M',x+s/2,y,'V',y-h),
    'E':n('M',x+w,t,'H',a,'V',d,'H',x+w,'M',a,m,'H',x+w-s*.45),
    'N':n('M',a,y,'V',y-h,'M',b,y,'V',y-h)+f'|{x:.1f},{y-h:.1f} {x+s*1.02:.1f},{y-h:.1f} {x+w:.1f},{y:.1f} {x+w-s*1.02:.1f},{y:.1f}',
    'D':n('M',a,t,'H',b-r,R+'1',b,t+r,'V',d-r,R+'1',b-r,d,'H',a,'Z'),
    'M':n('M',a,y,'V',y-h,'M',b,y,'V',y-h)+f'|{x:.1f},{y-h:.1f} {x+s*1.05:.1f},{y-h:.1f} {x+w/2:.1f},{y-h*.42:.1f} {x+w-s*1.05:.1f},{y-h:.1f} {x+w:.1f},{y-h:.1f} {x+w/2+s*.42:.1f},{y-h*.12:.1f} {x+w/2-s*.42:.1f},{y-h*.12:.1f}',
    'Y':n('M',(a+b)/2,y,'V',y-h*.42)+f'|{x:.1f},{y-h:.1f} {x+s*1.12:.1f},{y-h:.1f} {x+w/2:.1f},{y-h*.60:.1f} {x+w-s*1.12:.1f},{y-h:.1f} {x+w:.1f},{y-h:.1f} {x+w/2+s/2:.1f},{y-h*.38:.1f} {x+w/2-s/2:.1f},{y-h*.38:.1f}'}[c]
def el(c,x,y,w,h,s,akc=0,sk=1):
    p=lit(c,x,y,w,h,s).split('|'); o=f'<path d="{p[0]}" fill="none" stroke="currentColor" stroke-width="{s}" stroke-linejoin="miter"/>'
    if len(p)>1: o+=f'<polygon points="{p[1]}" fill="currentColor"/>'
    if akc: q=x+w/2; z=y-h-s*.42; o+=f'<polygon points="{q-s*.42:.1f},{z:.1f} {q+s*.30:.1f},{z-s*.95:.1f} {q+s*1.35:.1f},{z-s*.95:.1f} {q+s*.30:.1f},{z:.1f}" fill="currentColor"/>'
    return o
S=20; W=64; G=11; H0=88; K=23; L=[]; x=0; xs=[]
for i,c in enumerate('STOPIEN'):
    w=S if c=='I' else 58 if c in 'ET' else W; xs.append((x,w)); L.append(el(c,x,0,w,H0+K*i,S,c=='N')); x+=w+G
SZ=x-G; T=H0+K*6; pr=xs[3][0]+xs[3][1]; by=-(H0+K*3+15); hh=T+by; ws=[34,11,34,34,42,36]; g=(pr-sum(ws))/5; x=0; M=[]
for i,c in enumerate('SIODMY'): M.append(el(c,x,by,ws[i],hh,11,i==2)); x+=ws[i]+g
VB=(0,-(T+34),SZ,T+34); vb=' '.join(f'{v:.0f}' for v in (VB[0]-2,VB[1],VB[2]+4,VB[3]+2)); print(vb)
svg=f'<svg viewBox="{vb}" role="img" aria-label="Siódmy stopień"><g class="n1">{"".join(M)}</g>'+''.join(f'<g class="li l{i+1}">{p}</g>' for i,p in enumerate(L))+'</svg>'
open('logo.svg','w').write(svg)
h=f'''<body style="margin:0;background:#050405;display:flex;gap:90px;padding:60px;align-items:center"><style>svg{{overflow:visible;color:#ece2cd}}.l7{{color:#ff4a34;filter:drop-shadow(0 0 14px #ff3a2688)}}</style><div style="width:640px">{svg}</div><div style="width:240px">{svg}</div><div style="width:120px;background:#ddd0b2;padding:20px"><div style="--x:0">{svg.replace("<svg","<svg style='color:#211b15'")}</div></div></body>'''
open('p.html','w').write(h)
