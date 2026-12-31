import json,re
p='/tmp/mh/game/story.js'; s=open(p).read(); L=json.load(open('/tmp/mh/ext.json'))
K={}
for l in open('/tmp/mh/kwestie.txt'):
    l=l.rstrip('\n')
    if l: a,b=l.split('|',1); K[int(a)]=b
for i in sorted(K,reverse=True):
    a,b,w,t=L[i]; assert s[a:b]==t,i; assert '${' not in t,(i,t); s=s[:a]+K[i]+s[b:]
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:80]); s=s.replace(a,b)
def blk(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
for a,b in [l.split(' => ') for l in '''Teraz już wiem, dlaczego. Echa nie śpią. Czekają. => Teraz wiem, dlaczego. Echa nie śpią. Ja tylko myślałem, że śpię.
Nie pamiętam, żebym ją prostował. => Dziwne, nie pamiętam, żebym ją poprawiał.
Czyli mam tu otwarty rachunek. => Czyli to o mnie. O nim. Sam już nie wiem.
Tomek. Ładne imię. Moja matka też tak uważała. => Tomek. Tak jak ja.
Położyłem dłoń na kredzie. Pasowała. => Położyłem dłoń w obrysie dłoni. Pasowała co do milimetra.
Postawiłem but obok obrysu buta. Ten sam rozmiar. Popularny rozmiar. => Przyłożyłem but do obrysu. Ten sam rozmiar. No cóż, popularny.
Przeczytałem ją dwa razy. Potem przypomniałem sobie kapelusz. => Przeczytałem tabliczkę dwa razy. To samo nazwisko było w kapeluszu u Nadii.
Wzorzec: Tomasz Wolski. Gdzieś już powinienem był to nazwisko zobaczyć. => Na tabliczce jest nazwisko: Tomasz Wolski. Muszę sprawdzić, gdzie jeszcze się pojawia.
Pamiętam ten sufit. To pierwsza rzecz, jaką kiedykolwiek widziałem. => Pamiętam ten sufit. To pierwsza rzecz, jaką w życiu zobaczyłem.
Znam ten sufit. Nie wiem skąd. => Spojrzałem w sufit i miałem wrażenie, że już go kiedyś widziałem.
Ludzie mówią „proszę nie zaglądać” dokładnie tam, gdzie chcą, żeby ktoś wreszcie zajrzał. => Skoro mówi mi o tym drugi raz, to chyba chce, żebym tam zajrzał.
Tę umowę dał mi Halski. Reszta papierów jest u nich, w archiwum. => Tę umowę przyniósł mi Halski. Reszta dokumentów jest u nich, w archiwum.
Nie, coś się nie zgadza. => Nie, coś mi się tu nie zgadza.
Latarka: włącz ją i przesuwaj palcem lub myszą, a pokaże ukryte ślady => Masz latarkę. Włącz ją i podejdź bliżej, a zobaczysz ukryte ślady
Ktoś czeka' => Ktoś tu na ciebie czeka'
'Bruno ma coś dla mnie' => 'Bruno coś dla ciebie ma'
Tu się to skończy => Tu wszystko się wyjaśni
Nadia jest mi winna prawdę => Porozmawiaj jeszcze raz z Nadią
'Halski czeka' => 'Halski czeka na ciebie'
Pytam o sprawę 114 => Zapytaj o sprawę 114
Na razie nic => Na razie o nic nie pytaj
Pytaj. Ale ja mam kiepską pamięć, taka dzielnica. => Pytaj, tylko ja mam słabą pamięć. W tej okolicy tak jest zdrowiej.
Siedemnastego stycznia? Było pusto. Lało, nikt nie wychodził z domu. => Siedemnastego stycznia? Prawie nikogo, było pusto. Lało tak, że ludzie siedzieli w domach.
Tego, co spadł, nie znałem. Mówili, że jakiś urzędnik. => Tego, co spadł, nie znałem. Podobno jakiś urzędnik.
O dwudziestej trzeciej zamknąłem kasę i poszedłem spać. => O jedenastej zamknąłem bar i poszedłem spać.
Pod stołem? Dzieciaki drapią. Nie patrzę, co. => Pod stolikiem? Dzieciaki coś tam ciągle wydrapują. Nie czytam tego.
Tamtej nocy spałam. Obudziły mnie dopiero syreny. => Tamtej nocy spałam. Obudziły mnie dopiero syreny karetki.
Światło zgasło w całym domu. Burza, stara instalacja. => Światło zgasło w całym domu. Była burza, a instalacja jest stara.
Nikogo obcego nie widziałam. Drzwi miałam zamknięte. => Nikogo obcego nie widziałam. Miałam zamknięte drzwi.
Marek jest chory. Niczego nie pamięta i proszę go nie męczyć. => Marek jest chory. Nic nie pamięta. Proszę go nie męczyć.
„Zamknij oczy. Licz tylko kroki.” => „Powiedz mi tylko, jakie kroki słyszałeś.”
Zostaw go w spokoju => Nie męcz go teraz
O tamtej nocy nie wolno mi. Słowo się kończy, zanim je zacznę. => O tamtej nocy nie mogę mówić. Próbuję, ale słowa mi się urywają.
„Czego mam się przestraszyć?” => „Dlaczego miałbym się wycofać?”
„Pani mnie okłamuje.” => „Pani mnie okłamuje.”
„Przykro mi z powodu ojca.” => „Przykro mi z powodu pani taty.”
„Nie jestem twoim ojcem.” => „Nie jestem twoim tatą.”
„Pamiętam twój rower. Czerwony, bez dzwonka.” => „Pamiętam twój rower. Czerwony, bez dzwonka.”
['Milczeć','m'] => ['Nic nie mów','m']
Przyjechałem na Nadbrzeżną po zgłoszeniu. Kwadrans po północy, z ekipą. => Przyjechałem na Nadbrzeżną dopiero po zgłoszeniu. Chwilę po północy, razem z ekipą.
Pan Wolski zmarł na miejscu. Nic nie dało się zrobić. => Pan Wolski zmarł na miejscu. Nie dało się nic zrobić.
Lubiłem go. Rzetelny człowiek. Nie mieliśmy żadnego sporu. => Lubiłem go. Rzetelny pracownik. O nic się nie spieraliśmy.
Spinki? Mam ich kilkanaście par. Dlaczego pan pyta? => Spinki do mankietów? Mam kilkanaście par. Dlaczego pan pyta?
„Kupiła pani siedem lat za jego dwadzieścia minut.” => „Mógł przeżyć. Wystarczyło zadzwonić po karetkę.”
„To nie pani go zabiła.” => „To nie pani go zepchnęła.”
Wypić herbatę bez słowa => Wypij herbatę i nic nie mów
['Zaczynam mimo to','t'],['Jeszcze nie. Sprawdzę tablicę','n'] => ['Zaczynam mimo wszystko','t'],['Jeszcze nie, wrócę do tablicy','n']
Mam za mało wniosków, żeby ktokolwiek mi uwierzył. Mogę zacząć, ale będę się potykał o luki. => Mam jeszcze za mało wniosków i mogą mi nie uwierzyć. Zacząć mimo to?
Kiedy zacznę, nie będzie już powrotu do śledztwa. Wszyscy przyjdą, a rano i tak ktoś coś podpisze. => Zadzwonię po wszystkich i odtworzę tamtą noc. Potem nie będzie już powrotu do śledztwa.
Od czegoś musiało się zacząć. Automat pamięta godzinę. => Najpierw był telefon. Godzina jest na wydruku z automatu.
Domofon zapisał kartę, zanim cokolwiek się stało. => Halski wszedł, zanim zgasło światło. Domofon to zapisał.
Najpierw zgrzytnęła dźwignia. Marek słyszał ją przed upadkiem. => Marek najpierw słyszał zgrzyt dźwigni, a dopiero potem upadek.
W ciemności, po głosach, coś długo upadało. => Było już ciemno, słychać było głosy, a potem ktoś spadł.
Dwie minuty przed północą ktoś pobiegł do budki. => Dwie minuty przed północą Nadia była już w budce.
Zostało to, za co zapłacono Nadii. => Zostało to, co zrobili, zamiast wezwać karetkę.
Odtwarzam tamtą noc. Od czego się zaczęła? => Po kolei. Co wydarzyło się najpierw?
'Co było potem?' => 'A co było potem?'
Zrobił to Marek. Echo się zacięło => Zrobił to Marek, bo echo się zacięło
Klatka schodowa ucichła. Nawet deszcz przestał pukać. => Wszyscy patrzyli na mnie i czekali.
Podpisuję i odchodzę => Podpisuję i odchodzę
Rozsądnie. Dokumenty na nazwisko Wolski czekają w samochodzie. Bierze pan? => Rozsądnie. Dokumenty na nazwisko Wolski mam w samochodzie. Bierze je pan?
Jak miałem tu wejść przed wypadkiem? => Jak niby miałem tu wejść przed wypadkiem?
Co mnie łączy z tym stopniem? => Co mnie łączy z tym miejscem?
Oddać wszystko prokuratorowi => Oddaję wszystko prokuratorowi
Oddać kasetę tylko Lenie => Oddaję kasetę tylko Lenie
Przyjąć układ Halskiego => Przyjmuję ofertę Halskiego
Zeznawać jako ECHO-4 => Zeznawać w sądzie jako ECHO-4
Mam każdy dowód i każdy wniosek. Jest jeszcze jedno wyjście, o którym Halski nie pomyślał: świadek. => Mam wszystkie dowody. I jest jeszcze coś, o czym Halski nie pomyślał: pamiętam tamtą noc. Mogę być świadkiem.
Mam jego głos, jego twarz i jego sprawę. Jedna decyzja będzie moja. => Mam jego twarz i jego wspomnienia. Ale tę decyzję podejmę sam.
Rozpocznij śledztwo => Nowe śledztwo
Coś błyszczy w szczelinie => Coś błyszczy pod stopniem
Zdjęcie z miejsca śmierci => Zdjęcie ze schodów
Samochód, wróć do biura => Wróć samochodem do biura
Kreda na ścianie => Napis kredą'''.split('\n')]:
    if a==b: continue
    r(a,b,s.count(a) if a in("Na razie nic",) else 1)
blk("const CL={","const DED=","""const CL={
akta:['Akta sprawy 114','Zgon na schodach, 17 stycznia. Przyczyna: upadek po awarii światła. Świadków brak. Nazwisko ofiary jest zamalowane.'],
foto:['Zdjęcie z klatki','Półpiętro i obrys kredą. W głębi świeci się przycisk windy.'],
szuflada:['Rachunek za czynsz','Wynajmuję to biuro od dwudziestu jeden dni. Nazwisko osoby, która płaci, jest zamalowane.'],
sekretarka:['Wiadomość od klienta','Zniekształcony głos: „Proszę sprawdzić, czy na pewno spadł”.'],
automat:['Wydruk z automatu','23.10: rozmowa z prywatnym numerem Halskiego, minuta i cztery sekundy. 23.58: rozmowa z firmą Pamięć.'],
domofon:['Rejestr domofonu','23.31: wejście na kartę numer 01, dyrekcja.'],
rachunek:['Zeszyt Bruna','22.50: Tomek W., dwie herbaty, czeka na kogoś. 23.10: poszedł zadzwonić. Nie wrócił po resztę.'],
bezpiecznik:['Skrzynka bezpieczników','Bezpieczniki są całe. Dźwignię ktoś opuścił ręką, widać starty kurz.'],
porecz:['Rysy na poręczy','Pięć śladów po paznokciach, od spodu. Ktoś próbował się utrzymać.'],
spinka:['Spinka do mankietu','Mosiądz i granatowa emalia, znak firmy Pamięć. Leżała pod siódmym stopniem.'],
kroki:['Kroki, które słyszał Marek','Dwie osoby weszły na górę. Na dół zeszła jedna i wcale się nie spieszyła.'],
umowa:['Umowa Nadii','Siedem lat darmowej opieki nad echem Marka. W zamian Nadia nikomu nie powie, co widziała.'],
kapelusz:['Kapelusz z wieszaka','Przy wstążce jest karteczka: T. Wolski. Pasuje na mnie idealnie.'],
karta:['Karta Leny','Przepustka na nocną zmianę w archiwum Pamięci. Lena Wolska.'],
zgloszenie:['Karta wyjazdu Pamięci','00.09: oddycha, przytomny, prosi o światło. 00.14: skan. 00.31: zgon. Karetki nikt nie wezwał.'],
echo:['Tabliczka na tubie','ECHO-4. Skopiowano z: Tomasz Wolski. Uruchomiono dwadzieścia jeden dni temu.'],
raport:['Raport z audytu','Dwieście dwanaście ech zrobionych bez zgody. Podpisał T. Wolski. Miał go oddać dyrektorowi 17 stycznia wieczorem.'],
fotografia:['Zdjęcie z jubileuszu','18 stycznia rano. Dyrektor Halski się uśmiecha. Przy lewym mankiecie brakuje mu spinki.'],
tasma:['Kaseta „Dla Lenki”','Wolski nagrał ją i zostawił u Bruna, zanim poszedł na schody.']};
""")
def ded(i,n,t):
    global s
    m=re.search(r"(\{id:'"+i+r"',k:\[[^\]]*\],n:')[^']*(',t:')[^']*'",s); assert m,i; s=s[:m.start()]+m.group(1)+n+m.group(2)+t+"'"+s[m.end():]
ded('prad','Prąd był','W aktach jest awaria światła, a na zdjęciu świeci się przycisk windy. Ktoś wpisał do akt nieprawdę.')
ded('reka','Światło ktoś zgasił','Bezpieczniki są całe. Ktoś opuścił dźwignię, i to tylko dla czwartego i piątego piętra.')
ded('spotkanie','Byli umówieni','O 23.10 ofiara dzwoni do Halskiego. O 23.31 Halski wchodzi do budynku swoją kartą. A w aktach jest napisane, że przyjechał już po wszystkim.')
ded('dwoje','Ktoś go zepchnął','Na górę weszły dwie osoby. Jedna próbowała złapać się poręczy, druga spokojnie zeszła na dół.')
ded('najemca','To samo nazwisko','W kapeluszu z mieszkania Nadii jest nazwisko Wolski. Na moim rachunku pod tuszem widać to samo.')
ded('klient','Klientem jest córka','Klient wiedział, który stopień skrzypi. To Lena Wolska, córka ofiary. Ona mnie wynajęła.')
ded('spin','Spinka dyrektora','Następnego ranka Halskiemu brakuje spinki. Od siedmiu lat leży pod siódmym stopniem.')
ded('motyw','Motyw','Wolski miał raport, który mógł zniszczyć firmę. Zadzwonił i uprzedził o tym Halskiego. Dwadzieścia minut później Halski był na miejscu.')
ded('cena','Za co zapłacili Nadii','Człowiek na schodach jeszcze żył i mówił. Zamiast go ratować, zrobili mu skan. Nadia to widziała i dostała za milczenie siedem lat z Markiem.')
ded('ja','To ja jestem ofiarą','Tomasz Wolski umarł na tych schodach. Ja jestem jego echem. Uruchomili mnie trzy tygodnie temu.')
ded('glos','Nagranie potwierdza raport','Na taśmie Wolski sam mówi, z kim się spotka i dlaczego. Nikt już nie powie, że to był wypadek.')
blk("const PEOPLE=[","async function twist()","""const PEOPLE=[
{id:'tomasz',n:'Tomasz',if:()=>1,t:()=>knows('ja')?'To ja. Czwarte echo Tomasza Wolskiego. Mam trzy tygodnie i pamiętam całe jego życie.':'Prywatny detektyw, czyli ja. Mam biuro, płaszcz i kapelusz. Z ostatniego miesiąca pamiętam dziwnie mało.'},
{id:'bruno',n:'Bruno',if:()=>G.f.bruno0,t:()=>has('tasma')?'Przez siedem lat przechowywał kasetę i nikomu o niej nie powiedział.':'Barman z „Pod Zerem”. Zachowuje się tak, jakby mnie skądś znał.'},
{id:'nadia',n:'Nadia Morawska',if:()=>G.f.nadia0,t:()=>G.f.wyzn?'Zadzwoniła po pomoc, a przyjechała Pamięć. Za milczenie pozwolili jej zatrzymać Marka.':'Mieszka w lokalu 14. Na mój widok upuściła filiżankę.'},
{id:'marek',n:'Marek',if:()=>G.f.marek0,t:()=>'Echo męża Nadii. Świetnie pamięta dźwięki. Ktoś zablokował mu część wspomnień z tamtej nocy.'},
{id:'lena',n:'Lena',if:()=>G.f.lena0||G.f.lenaBar,t:()=>G.f.lena0?'Córka ofiary. Cztery lata temu zatrudniła się w Pamięci, żeby dostać się do archiwum.':'Dziewczyna z baru, turkusowe włosy. Przyglądała mi się przez cały czas.'},
{id:'halski',n:'Janusz Halski',if:()=>G.f.halski||knows('spotkanie'),t:()=>G.f.halski?'Dyrektor Pamięci. Chce, żebym podpisał, że to był wypadek.':'Dyrektor Pamięci. Według akt przyjechał po wypadku. Według domofonu był tam wcześniej.'}];
const LOG=[
[()=>1,'Mam sprawdzić sprawę 114. Siedem lat temu ktoś zginął na schodach przy Nadbrzeżnej 7.'],
[()=>knows('prad'),'W aktach jest nieprawda. Tamtej nocy na klatce był prąd.'],
[()=>G.f.kod,'Bruno podał mi kod do bramy: 1701. To data tamtej nocy.'],
[()=>has('kroki'),'Marek słyszał, jak dwie osoby wchodzą na górę, a schodzi tylko jedna.'],
[()=>G.f.lena0,'Lena jest córką ofiary. Dała mi kartę do archiwum Pamięci.'],
[()=>knows('ja'),'Ofiara to Tomasz Wolski. Ja jestem jego echem.'],
[()=>G.f.halski,'Halski proponuje mi dokumenty Wolskiego, jeśli podpiszę, że to był wypadek.'],
[()=>G.f.wyzn,'Nadia opowiedziała mi, co widziała.']];
const goal=()=>!has('akta','foto')?'Przejrzyj akta i zdjęcie na biurku':!knows('prad')?'Otwórz tablicę i połącz akta ze zdjęciem':!has('automat')&&!G.f.kod?'Rozejrzyj się po ulicy Nadbrzeżnej':!G.f.kod?'Porozmawiaj z Brunem w barze':!G.f.nadia0?'Wejdź do bramy, kod 1701. Czwarte piętro, lokal 14':!has('kroki')?'Porozmawiaj z Nadią i Markiem. Sprawdź klatkę z latarką':!G.f.lena0?'Wróć do biura, ktoś tam czeka':!has('echo','zgloszenie','raport')?'Przeszukaj archiwum Pamięci':!knows('ja')?(has('kapelusz')?'Sprawdź na tablicy, kto zginął na schodach':'Obejrzyj kapelusz na wieszaku u Nadii'):!G.f.halski?'Wróć do Pamięci i porozmawiaj z Halskim':!G.f.wyzn?'Porozmawiaj jeszcze raz z Nadią':!has('tasma')?'Zajrzyj do Bruna albo idź od razu na schody':'Idź na schody i odtwórz tamtą noc';
""")
blk("const END={","// ── start ──","""const END={
wypadek:['Wypadek',['Podpisałem. Pięć zdań, ta sama pieczątka co siedem lat temu.','Lena nic nie powiedziała. Zeszła po schodach i nawet się nie obejrzała.','Rano znów zadzwonił telefon. Tym razem zdążyłem odebrać. Ktoś w słuchawce prosił, żeby zapalić światło.']],
kobieta:['Nadia',['Nadia się nie broniła. Od siedmiu lat czekała, aż ktoś po nią przyjdzie.','Marka wyłączyli tego samego dnia w południe. Technik mówił, że do końca o nią pytał.','Halski przysłał mi kwiaty. W kopercie był czek i podziękowanie za współpracę.']],
maszyna:['Usterka',['W aktach napisali, że zawiniło uszkodzone echo. Firma przeprosiła klientów.','Marek się nie bronił, bo nie umiał. Nadia zapytała tylko, czy ze mną zrobią to samo.','Tydzień później zaczęli sprawdzać pozostałe echa. Mój numer też był na liście.']],
nazwisko:['Za mało dowodów',['Miałem rację, ale nie umiałem tego udowodnić.','Halski wyszedł przed południem. Sąd uznał, że echo nie może nikogo oskarżać, a reszta to za mało.','Lena powiesiła na moich drzwiach tabliczkę z nazwiskiem. Powiedziała, żebym spróbował jeszcze raz, kiedy będę miał wszystko.']],
wolski:['Sprawa Wolskiego',['Kaseta, dokumenty, spinka i zeznanie Nadii. Prokurator czytał to do rana.','Halski dostał dwadzieścia pięć lat. Sąd kazał też wyłączyć wszystkie echa, siedemnastego stycznia o północy.','Nadia i Marek tańczyli tego wieczoru w kuchni. Ja siedziałem z Leną na siódmym stopniu. Kiedy zgasło światło, trzymała mnie za rękę.']],
umowa:['Nowe życie',['Nazywam się Tomasz Wolski. Mam dowód, mieszkanie i emeryturę. W papierach wszystko się zgadza.','Lena przyszła tylko raz. Słyszałem, jak stoi za drzwiami. Nie zadzwoniła.','W nocy śnią mi się kroki na schodach. Dwie osoby idą na górę. Zawsze budzę się, zanim jedna z nich zejdzie.']],
lena:['Halo, Lena?',['Oddałem jej kasetę i wyszedłem. Raport nie trafił do sądu. Lena położyła go Halskiemu na biurku i dała mu dzień na złożenie dymisji.','Nikogo nie wyłączyli. Ale Halski też nie poszedł siedzieć. Mieszka sam w wielkim domu i nikt go nie odwiedza.','Wieczorem do niej zadzwoniłem. „Halo, Lena?”. Długo się nie odzywała. A potem zapytała, czy nadal słodzę dwie kostki.']],
swiadek:['Świadek ECHO-4',['Stanąłem przed sądem w jego płaszczu i przedstawiłem się: ECHO-4. Sędzia poprosił, żebym powtórzył.','Opowiedziałem, co pamiętam. Ciemność, czyjeś ręce na plecach i to, jak prosiłem, żeby zapalić światło. Powiedziałem też, że echa to nie dowody. Jesteśmy świadkami.','Halski dostał wyrok za zabójstwo i za dwieście dwanaście nielegalnych kopii. Ech nie wyłączono, bo świadków się nie wyłącza.','Lena naprawiła siódmy stopień. Trochę mi brakuje tego skrzypienia. Na drzwiach biura wisi nowa tabliczka: „ECHO-4, detektyw”. A Bruno dopisał mi w barze: „na kreskę też może być”.']]};
""")
open(p,'w').write(s)
p='/tmp/mh/game/engine.js'; s=open(p).read()
r("Już powiedziałem wszystko, co mam na ten temat.","Nic więcej o tym nie wiem.") ; r("A co to ma do rzeczy?\\n- Nie trafiłem. Cierpliwość po drugiej stronie stołu też się kończy.","A co to ma wspólnego?\\n-: Zły trop. Jeszcze kilka takich pytań i skończymy rozmowę.")
r("Wybierz dwa dowody, które się ze sobą kłócą albo wzajemnie tłumaczą, i naciśnij „Połącz”.","Wybierz dwa dowody, które do siebie pasują albo sobie przeczą, i naciśnij „Połącz”."); r("Tych dwóch rzeczy nic nie łączy","Nie widzę tu związku"); r("'To już wiem'","'To już ustaliłem'"); r("Wybierz dwa dowody'","Najpierw wybierz dwa dowody'"); r("Teczka jest pusta. Rozejrzyj się po biurze.","Nic tu jeszcze nie ma. Rozejrzyj się po biurze."); r("Zakończenia poznane na tym urządzeniu:","Odkryte zakończenia:"); r("Latarka coś odsłoniła","Latarka coś odkryła"); r("Jeszcze nie wiem, gdzie","Miejsce jeszcze nieznane"); r("'Tu jesteś</small>'","'Tu jesteś</small>'") if 0 else None; r("Głos z taśmy","Tomasz Wolski, nagranie"); r("Poznane: ${ends().length}.","Odkryte: ${ends().length}.")
r("['Klient','']","['Głos w słuchawce','']"); r("'Naciskaj'","'Dopytaj'"); r("'Zakończ'","'Skończ rozmowę'")
r("`Dalej (${i+1}/${s.length})`","`Następne pytanie (${i+1}/${s.length})`")
open(p,'w').write(s)
