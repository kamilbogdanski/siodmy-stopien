# nazwa pliku nagrania liczona z głosu i tekstu (tak samo liczy ją dzwiek/lektor.js)
import re
V={'T':'t','-':'t','G':'g','K':'k','H':'h','B':'b','M':'m','N':'n','L':'l','W':'w','P':'p','I':'i'}
def key(w,t):
    a,b=0x811c9dc5,0x1b873593
    for c in V[w]+'|'+re.sub(r'\s+',' ',t).strip():
        k=ord(c); a=((a^k)*16777619)&0xffffffff; b=((b^k)*2246822519)&0xffffffff; b=(b^(b>>13))&0xffffffff
    def r36(n):
        s=''
        while n: n,d=divmod(n,36); s='0123456789abcdefghijklmnopqrstuvwxyz'[d]+s
        return s or '0'
    return r36(a)+r36(b)[:3]
