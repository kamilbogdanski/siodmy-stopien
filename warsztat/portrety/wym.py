# z położenia oczu i ust liczy kadry do zywa.py: wym.py NAZWA lewe_oko_x y prawe_oko_x y usta_x y [gamma]
import json,sys
n=sys.argv[1];a,b,c,d,mx,my=map(float,sys.argv[2:8]);e=((c-a)**2+(d-b)**2)**.5;ex,ey=(a+c)/2,(b+d)/2;T=json.load(open('/tmp/lp/twarze.json'));r=round
e=max(e,(my-ey)*.9)
T[n]=dict(twarz=[r((ex+mx)/2),r(ey+.42*e),r(3.05*e)],usta=[r(mx-.8*e),r(my-.6*e),r(1.6*e),r(1.5*e)],oczy=[r(ex-1.1*e),r(ey-.42*e),r(2.2*e),r(.84*e)],szyja=[r(mx),r(my+.85*e)],gamma=float(sys.argv[8]) if len(sys.argv)>8 else .8)
json.dump(T,open('/tmp/lp/twarze.json','w'));print(T[n])
