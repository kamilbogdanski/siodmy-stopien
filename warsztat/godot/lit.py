import re,glob
M='/root/w/mod/siodmy-stopien/'
def war(t):
    def f(m):
        c,a,b=m.group(1),m.group(2),m.group(3);ks=[]
        for x in c.split('&&'):
            x=x.strip();r=re.fullmatch(r"(!?)(?:(knows|has)\('(\w+)'\)|G\.f\.(\w+))",x)
            if not r and x=='jw': ks.append('fakt:wera0');continue
            assert r,c
            n,k,v,g=r.groups()
            assert not(n and k!='has'),c
            ks.append(('fakt:'+g) if g else ('brak:' if n else {'knows':'wiem:','has':'mam:'}[k])+v)
        return '{'+','.join(ks)+'|'+a.replace('\\n','\n').strip('\n')+'|'+b.replace('\\n','\n').strip('\n')+'}' if not a.startswith('\\n') else '\n{'+','.join(ks)+'|'+a.replace('\\n','').strip()+'|'+b.replace('\\n','').strip()+'}'
    t=re.sub(r"\$\{([^`]+?)\s*\?\s*'(.*?)'\s*:\s*'(.*?)'\}",f,t,flags=re.S);return t.replace('${HI[k]}','{podpowiedz}').strip()
def lits(f):
    s=open(M+f).read(); return [war(x) for x in re.findall(r"`([^`]*)`",s) if re.match(r'\s*[A-Z-]: ',x)]
if __name__=='__main__':
    old=open('/root/w/g0/siodmy-stopien/fabula/rozmowy.txt').read()
    old=set(b.split(']\n',1)[1].strip() for b in old.split('\n[')[1:])
    al=set()
    for f in sorted(glob.glob(M+'fabula/**/*.js',recursive=True)):
        f=f[len(M):]
        L=lits(f);al|=set(L)
        print('=====',f)
        for i,x in enumerate(L):
            if x not in old: print(i,repr(x[:90]))
    print('STARE bez odpowiednika');[print(repr(x[:100])) for x in old if x not in al]
