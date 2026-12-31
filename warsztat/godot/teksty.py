import re,os
from lit import lits,war,M
P='/root/w/gra/'
old=open('/root/w/g0/siodmy-stopien/fabula/rozmowy.txt').read()
B={b.split(']\n',1)[0].strip('[\n'):b.split(']\n',1)[1].strip() for b in ('\n'+old).split('\n[')[1:]}
W={'wniosek':'wnioski'}
F={}
def dod(k,t): 
    f,s=k.split('.',1); assert k not in KK,k; KK.add(k); F.setdefault(f,[]).append((s,t))
KK=set()
N=lits('fabula/rozmowy/nadia.js'); B['nadia.po_peknieciu']=N[2]
a,b=B['final.koniec'].split('\n-: Halski usiadł');B['final.potwierdzenie']=a;B['final.koniec']='-: Halski usiadł'+b
for k,t in B.items():
    p,s=k.split('.',1); 
    if k=='kaseta.nagranie': k='m14.nagranie'
    elif p in W: k=W[p]+'.'+s
    dod(k,t)
def nowe(f,naz):
    L=lits(f); naz=naz.split(); assert len(L)==len(naz),(f,len(L),len(naz))
    for n,t in zip(naz,L):
        if n!='_': dod(n,t)
nowe('fabula/miejsca/cmentarz.js',' '.join('cmentarz.'+x for x in 'intro grob_znowu grob grob_k grob_o grob_w lilie lilie_po znicz znicz_po kaplica lawka sasiad'.split()))
nowe('fabula/miejsca/komisariat.js',' '.join('komisariat.'+x for x in 'intro dyzur dyzur_po depozyt_nie depozyt depozyt_po telefon_wie telefon listy zegar zdjecie cela lawka'.split()))
nowe('fabula/miejsca/sadowa.js',' '.join('sadowa.'+x for x in 'intro kreski walizka walizka_po lustro_nie lustro_ja lustro kubki maszyna notes notes_po rower lozko rysunki okno'.split())+' '+' '.join('lena.sadowa'+x for x in ' _bilety _k _h _s _wie _nie'.split(' ')))
nowe('fabula/miejsca/willa.js',' '.join('willa.'+x for x in 'intro portret slub sejf_pusty sejf sejf_a sejf_b sejf_c czek toaletka prawa_para prawa fortepian telefon_juz telefon_nie telefon kieliszki taras'.split()))
nowe('fabula/rozmowy/kania.js',' '.join('kania.'+x for x in 'pierwszy czek czeka klucze_ma szuflada z1 z1_bezpiecznik z1_foto z2 z2_dyzur z2_zgloszenie z3 z3_kapelusz z4 z4_czek koniec pekl odp_m odp_d odp_p pekl_po cmentarz cmentarz_s cmentarz_r cmentarz_z'.split()))
H=lits('fabula/rozmowy/halski.js');dod('halski.z1_dyzur',H[3]);dod('halski.z1_czek',H[4])
A=lits('fabula/rozmowy/marek.js');dod('marek.notes_p',A[1]);dod('marek.notes_n',A[2])
dod('nadia.znicz',N[0])
V=lits('fabula/rozmowy/wera.js');dod('wera.z1_prawa',V[23]);dod('wera.z2_bilety',V[26]);dod('wera.z3_lilie',V[30])
s=open(M+'zakonczenia/sciezki.js').read()
for x in re.findall(r"`([^`]*)`",s):
    if 'sierżant Kania' in x: dod('final.kania',war(x))
OS={'bruno','nadia','marek','lena','halski','wera','kania'}
OP={'final':'Finał: odtworzenie nocy, oskarżenie i pytania Halskiego.','wnioski':'Myśli po połączeniu dwóch dowodów na tablicy.'}
for f,L in F.items():
    d='fabula/' if f in OP else 'fabula/rozmowy/' if f in OS else 'fabula/miejsca/'
    os.makedirs(P+d,exist_ok=True)
    o=[f'# {OP.get(f) or ("Rozmowy z postacią: "+f if f in OS else "Miejsce: "+f)}','# Zasady zapisu są w fabula/CZYTAJ.md. Kto wywołuje dany fragment, widać w pliku '+('final.gd' if f=='final' else 'wnioski.gd' if f=='wnioski' else f+'.gd')+' obok.','']
    for s,t in L: o+=[f'[{s}]',t,'']
    open(P+d+f+'.txt','w').write('\n'.join(o))
print({k:len(v) for k,v in F.items()})
