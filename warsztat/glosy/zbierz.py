# Zbiera z wersji przeglądarkowej (przegladarka/) wszystkie teksty do przeczytania i aktualizuje dzwiek/glosy/spis.json.
# Uruchom z dowolnego miejsca: python3 warsztat/glosy/zbierz.py [--sprawdz]
# Wypisuje kwestie bez nagrania i nagrania, których nikt już nie używa. Z --sprawdz niczego nie zapisuje.
import re,json,os,sys
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','przegladarka'))+'/'
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from klucz import key
czytaj=lambda f:open(R+f,encoding='utf-8').read()
LIT=re.compile(r"'(?:[^'\\\n]|\\.)*'|\"(?:[^\"\\\n]|\\.)*\"")
def szablon(s,i): # koniec tekstu w odwrotnych apostrofach
    j=i+1; d=0
    while True:
        if s[j]=='`' and d==0: return j+1
        if s[j:j+2]=='${': d+=1; j+=2; continue
        if d and s[j]=='}': d-=1
        j+=1
def zwin(s): # usuwa odstępy i komentarze poza tekstami, żeby układ pliku nie miał znaczenia
    o=[]; i=0
    while i<len(s):
        c=s[i]
        if c=='`': j=szablon(s,i); o.append(s[i:j]); i=j; continue
        m=LIT.match(s,i) if c in '\'"' else None
        if m:
            t=m[0]
            if c=='"': t="'"+t[1:-1].replace('\\"','"').replace("'","\\'")+"'"
            o.append(t); i=m.end(); continue
        if s.startswith('//',i): i=s.find('\n',i); i=len(s) if i<0 else i; continue
        if c.isspace():
            while i<len(s) and s[i].isspace(): i+=1
            a=o[-1][-1] if o else ''; b=s[i] if i<len(s) else ''
            if re.match(r'\w',a) and re.match(r'\w',b): o.append(' ')
            continue
        if c in ')]}' and o and o[-1]==',': o.pop()
        o.append(c); i+=1
    return ''.join(o)
KOLEJ=[('fabula/dowody.js',0),('fabula/wnioski.js',0),('fabula/dziennik.js',0),*[(f'fabula/miejsca/{m}.js',i) for i,m in enumerate('biuro ulica bar schody m14 lab'.split())],*[(f'fabula/miejsca/{m}.js',8) for m in 'komisariat sadowa willa cmentarz'.split()],*[(f'fabula/rozmowy/{a}.js',b) for a,b in(('lena',6),('bruno',2),('nadia',4),('marek',4),('halski',5),('wera',6),('kania',8))],('fabula/final.js',7),('zakonczenia/sciezki.js',7),('zakonczenia/opisy.js',7)]
S=''; sek=[]
for f,q in KOLEJ: sek.append((len(S),q)); S+=zwin(czytaj(f))+'\n'
sek.append((S.find('async function lenaBar'),2)); sek.append((S.find('async function lenaTalk'),6))
F=zwin(czytaj('fabula/czolowka.js')+czytaj('silnik/menu.js')); H=czytaj('silnik/strona.html')
out=[]; seen=set()
def add(w,t,p):
    t=re.sub(r'\s+',' ',t).strip()
    if t and (w,t) not in seen: seen.add((w,t)); out.append((w,t,p))
def warianty(t): # rozwija ${warunek?A:B}
    m=re.search(r"\$\{((?:[^{}`']|'(?:[^'\\]|\\.)*'|`[^`]*`)*)\}",t)
    if not m: return [t]
    e=m[1]; o=[a or b for a,b in re.findall(r"[?:]\s*(?:'((?:[^'\\]|\\.)*)'|`([^`]*)`)",e)]+(['']if re.search(r":\s*''",e) else [])
    if not o: print('POMIJAM',e[:80]); return []
    return [q for x in o for q in warianty(t[:m.start()]+x.replace('\\n','\n')+t[m.end():])]
def linie(t,p):
    for v in warianty(t):
        for l in v.strip().split('\n'):
            m=re.match(r'^([A-Z-]):?\s+(.*)$',l.strip())
            if m: add(m[1],m[2],p)
def szablony(s):
    i=0
    while True:
        i=s.find('`',i)
        if i<0: return
        j=i+1; d=0
        while True:
            if s[j]=='`' and d==0: break
            if s[j:j+2]=='${': d+=1; j+=2; continue
            if d and s[j]=='}': d-=1
            j+=1
        yield i,s[i+1:j]; i=j+1
pk=lambda i:[p for a,p in sorted(sek) if a<=i][-1]
for i,t in szablony(S): linie(t,pk(i))
Q=r"'((?:[^'\\]|\\.)*)'"
for m in re.finditer(r"interro\('(\w+)','(\w)',\[",S):
    e=S.find('],()=>',m.end())
    for q in re.finditer(r"\{t:"+Q,S[m.end():e]): add(m[2],q[1],pk(m.start()))
for m in re.finditer(r"choose\(",S): # treść pytania i odpowiedzi
    d=0; j=m.end()-1; st=None
    while True:
        c=S[j]
        if c=="'": j=re.compile(Q).match(S,j).end(); continue
        if c in '([{': d+=1
        if c in ')]}':
            d-=1
            if d==0: break
        j+=1
    a=S[m.end():j]; p=pk(m.start())
    for q in re.findall(r"\["+Q+r",'\w",a): add('I',q,p)
    q=re.search(r"\],?'(.)',(.*)$",a,re.S)
    if q:
        for x in re.findall(Q,q[2]): add(q[1],x,p)
for x in re.findall(Q,S[S.find('const EV='):S.find(';let k=0,er=0')])[:12]:
    if x[0].isupper(): add('I',x,7)
hi=re.findall(Q,re.search(r"HI=\[(.*?)\];",S,re.S)[1]); [add('-','Nie, coś mi się tu nie zgadza. '+x,7) for x in hi]
for x in ['A co było potem?','Po kolei. Co wydarzyło się najpierw?']: add('-',x,7)
e=S[S.find('for(const[q,a,g,b]of['):S.find(')]of' if 0 else ')ending' if 0 else '{await say(\'H\',q)')]
for q in re.findall(r"\["+Q+r",\[",e): add('H',q,7)
cl=S[S.find('const CL='):S.find('const DED')]
for a,b,c in re.findall(r"[{,](\w+):\["+Q+","+Q,cl): add('I',b,0); add('I',c,0)
de=S[S.find('const DED'):S.find('async function twist')]
for a,b in re.findall(r"n:"+Q+r",t:"+Q,de): add('I','Nowy wniosek: '+a,0); add('I',b,0)
for m in re.finditer(r"[,{]l:"+Q,S): add('I',m[1],pk(m.start()))
for m in re.finditer(r"const (MIEJSCE_\w+)=\{n:"+Q,S): add('I',m[2],0)
g=S[S.find('const goal='):S.find('const lamp=')]
for x in re.findall(r"[?:]"+Q,g): add('I','Teraz: '+x,0)
en=S[S.find('const END='):]; en=en[:en.find(']]};')]
for a,b in re.findall(r"\w+:\["+Q+r",\[(.*?)\]\]?[,\n]?",en+']]',re.S):
    add('I',a,7); [add('-',x,7) for x in re.findall(Q,b)]
for x in re.findall(Q,re.search(r"const DOPISEK_WERA=\{(.*?)\};",S)[1]): add('-',x,7)
KW=dict(re.findall(Q+":'(\\w)'",re.search(r"const KW=\{(.*?)\};",F,re.S)[1]))
for x in re.findall(r"await say\("+Q,F): add(KW.get(x,'-'),x,0)
for x in re.findall(r"karta\("+Q,F): add('I',x,0)
for x in re.findall(r"<button[^>]*>(?:<span>)?([^<]+)",H): add('I',x.strip().rstrip(':'),0)
for x in 'Dopytaj|Pokaż dowód|Skończ rozmowę|Dalej|Latarka coś odkryła|Najpierw wybierz dwa dowody|To już ustaliłem|Nie widzę tu związku|Czytanie dialogów włączone.|Czytanie dialogów|Zacząć od nowa? Zapis zniknie|Zacznij od nowa|Miejsce jeszcze nieznane'.split('|'): add('I',x,0)
for i in range(1,6):
    for j in range(3,6):
        if i<=j: add('I',f'Dalej ({i}/{j})',0)
for m in re.finditer(r"const MIEJSCE_(?:KOMISARIAT|SADOWA|WILLA|CMENTARZ)=\{n:"+Q,S): add('I','Nowe miejsce na mapie: '+m[1],8)
for w in 'BNHWP':
    add(w,'Nic więcej o tym nie wiem.',2); add(w,'A co to ma wspólnego?',2)
add('-','Zły trop. Jeszcze kilka takich pytań i skończymy rozmowę.',2)
P=R+'dzwiek/glosy/'; stary=json.load(open(P+'spis.json',encoding='utf-8')); nowe={key(w,t):dict(plik=key(w,t),glos=w,paczka=p,tekst=t) for w,t,p in out}
wynik=[{**nowe[x['plik']],'paczka':x['paczka']} for x in stary if x['plik'] in nowe]; jest={x['plik'] for x in wynik}; wynik+=[x for k,x in nowe.items() if k not in jest]
bez=[x for x in wynik if not os.path.exists(P+x['plik']+'.mp3')]; zbedne=[x for x in stary if x['plik'] not in nowe]
print(f'kwestii: {len(wynik)}, bez nagrania: {len(bez)}, już nieużywanych: {len(zbedne)}')
for x in bez: print('  nagraj ',x['plik'],x['glos']+':',x['tekst'])
for x in zbedne: print('  zbędne ',x['plik'],x['glos']+':',x['tekst'])
if '--sprawdz' not in sys.argv: open(P+'spis.json','w',encoding='utf-8').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in wynik)+'\n]\n')
