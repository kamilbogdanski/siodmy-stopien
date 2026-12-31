# przelicza tylko siatkę chodzenia pokoju (bez renderowania): siatki.py pokój
import sys,json,importlib; n=sys.argv[1]; sys.argv=[sys.argv[0]]
m=importlib.import_module('r_'+n); (m.f if hasattr(m,'f') else m.bar)(); import iso
p=f'/tmp/mh/rooms/{n}.json'; r=json.load(open(p)); r['nav']=iso.ROOM['nav']; json.dump(r,open(p,'w')); print('OK',n)
