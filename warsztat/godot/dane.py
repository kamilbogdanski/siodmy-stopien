import json,subprocess,os,shutil,glob
from PIL import Image
M='/root/w/mod/siodmy-stopien/';P='/root/w/gra/';O='/root/w/g0/siodmy-stopien/'
rd=lambda f:open(M+f).read()
MI='biuro ulica bar schody m14 lab komisariat sadowa willa cmentarz'.split()
js=''.join(rd('scenografia/%s/uklad.js'%r)+'\n' for r in MI)+'const has=()=>0,knows=()=>0;let G={f:{}};const talk=0,snd=0;\n'+rd('fabula/dowody.js')+rd('fabula/wnioski.js')+rd('zakonczenia/opisy.js')+''.join(rd('fabula/miejsca/%s.js'%r)+'\n' for r in MI)+'const brunoTalk=0,lenaTalk=0,halskiTalk=0,marekTalk=0,nadiaTalk=0,kaniaTalk=0,kaniaGrob=0;\n'+'\nconst R={'+','.join('%s:[MIEJSCE_%s,UKLAD_%s]'%(r,r.upper(),r.upper()) for r in MI)+'''};
for(const k in R){const [r,u]=R[k];R[k]={n:r.n,start:r.start,from:r.from||{},osoby:u.postacie||{},hots:r.hots.map(h=>({id:h.id,l:h.l,p:h.p,at:h.at,to:h.to||'',hid:h.hid?1:0}))}}
console.log(JSON.stringify({CL,D:[...DODATKOWE],DED:DED.map(d=>({id:d.id,k:d.k,n:d.n,t:d.t,auto:!!d.auto,extra:!!d.extra})),END,R}))'''
open('/tmp/g.js','w').write(js);r=subprocess.run(['node','/tmp/g.js'],capture_output=True,text=True);assert r.returncode==0,r.stderr[:1500]
d=json.loads(r.stdout);json.dump(d['R'],open('/root/w/narz/pokoje.json','w'),ensure_ascii=False)
q=lambda s:json.dumps(s,ensure_ascii=False)
def w(f,t): os.makedirs(os.path.dirname(P+f),exist_ok=True);open(P+f,'w').write(t)
w('fabula/dowody.gd','''class_name Dowody
extends RefCounted
## Dowody. Kolejność na liście to kolejność na tablicy.
## Obraz dowodu leży w grafika/dowody/<klucz>.webp.

## klucz: [nazwa, opis]
const LISTA := {
'''+''.join(f'\t{q(k)}: [{q(v[0])}, {q(v[1])}],\n' for k,v in d['CL'].items())+'''}

## Rozszerzają śledztwo, ale żadne zakończenie ich nie wymaga.
const DODATKOWE: Array[String] = ['''+', '.join(q(x) for x in d['D'])+''']
''')
w('fabula/wnioski.gd','''class_name Wnioski
extends Scena
## Wnioski z tablicy. Funkcja wniosek_<id> odgrywa scenę po odkryciu, teksty tych scen są w wnioski.txt.

## z: para dowodów do połączenia. auto: tablica zamyka się sama. dodatkowy: żadne zakończenie go nie wymaga.
const LISTA := [
'''+''.join(f'\t{{id = {q(x["id"])}, z = [{q(x["k"][0])}, {q(x["k"][1])}], nazwa = {q(x["n"])}, auto = {str(x["auto"]).lower()}, dodatkowy = {str(x["extra"]).lower()},\n\t\ttekst = {q(x["t"])}}},\n' for x in d['DED'])+''']


func wniosek_prad() -> void:
	await rozmowa("wnioski.prad")

func wniosek_dzwignia() -> void:
	await rozmowa("wnioski.dzwignia")

func wniosek_najemca() -> void:
	await rozmowa("wnioski.najemca")

func wniosek_ja() -> void:
	Dzwiek.graj("serce")
	await rozmowa("wnioski.ja")
	Dzwiek.graj("serce")
	ustal("ja")
''')
w('zakonczenia/opisy.gd','''class_name Zakonczenia
extends RefCounted
## Teksty dziesięciu zakończeń. Które kiedy wypada, opisuje SCIEZKI.md, a wybory są w sciezki.gd.

## klucz: [tytuł, [akapity]]
const LISTA := {
'''+''.join(f'\t{q(k)}: [{q(v[0])}, [\n'+''.join(f'\t\t{q(x)},\n' for x in v[1])+'\t]],\n' for k,v in d['END'].items())+'''}

## Zdanie o Werze przed ostatnim akapitem zakończeń wolski, swiadek i lena.
const WERA_ZATRZYMANA := "Werę zatrzymali na dworcu. Miała bilet w jedną stronę i dwie walizki. Druga była pusta. Powiedziała, że to na mnie czekała."
const WERA_WYJECHALA := "Wera Halska wyjechała jeszcze tej samej nocy. Na moim biurku zostawiła kieliszek ze śladem szminki. Pełny."


static func dopisek_o_werze(klucz: String) -> String:
	if not klucz in ["wolski", "swiadek", "lena"] or not (Stan.fakt("wera0") or Stan.fakt("wera1")):
		return ""
	return WERA_ZATRZYMANA if Stan.fakt("weraWin") and klucz != "lena" else WERA_WYJECHALA
''')
# zasoby
def cp(a,b): os.makedirs(os.path.dirname(P+b),exist_ok=True);shutil.copyfile(a,P+b)
for f in glob.glob(M+'grafika/dowody/*.webp'): cp(f,'grafika/dowody/'+os.path.basename(f))
for f in glob.glob(M+'grafika/film/*.webp'): cp(f,'grafika/film/'+os.path.basename(f))
for f in glob.glob(O+'zasoby/film/logo_*.png'): cp(f,'grafika/film/'+os.path.basename(f))
for f in glob.glob(O+'zasoby/czcionki/*'):
    if not f.endswith('.import'): cp(f,'grafika/czcionki/'+os.path.basename(f))
cp(O+'zasoby/ikona.png','grafika/ikona.png');cp(O+'zasoby/snop.res','grafika/snop.res')
for f in glob.glob(O+'silnik/shadery/*.gdshader'): cp(f,'grafika/shadery/'+os.path.basename(f))
for f in glob.glob(O+'zasoby/dzwieki/*.ogg'):
    n=os.path.basename(f);cp(f,('dzwiek/muzyka/' if n.startswith(('muzyka','tlo_')) else 'dzwiek/odglosy/')+n)
for f in glob.glob(M+'dzwiek/glosy/*.mp3'): cp(f,'dzwiek/glosy/'+os.path.basename(f))
cp(M+'postacie/LICENCJA-Microsoft-Rocketbox.md','postacie/LICENCJA-Microsoft-Rocketbox.md')
for n in 'tomasz nadia marek lena bruno halski wera'.split(): cp(O+f'zasoby/portrety/{n}.webp',f'postacie/{n}/portret.webp')
os.makedirs(P+'postacie/kania',exist_ok=True)
im=Image.open('/root/w/nak/rendery/P2_kania.png');im.save(P+'postacie/kania/portret.webp',quality=92,exact=True)
for f in glob.glob('/root/w/nak/rendery/dowody/*.png'):
    n=os.path.basename(f)[:-4]
    if os.path.exists(P+f'grafika/dowody/{n}.webp'): Image.open(f).convert('RGB').save(P+f'grafika/dowody/{n}.webp',quality=90)
for n in os.listdir(O+'zasoby/dowody'):
    if n.endswith('.webp'): cp(O+'zasoby/dowody/'+n,'grafika/dowody/'+n)
