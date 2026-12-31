const DED = [
  {
    id: 'prad',
    k: ['akta', 'foto'],
    n: 'Prąd był',
    t: 'W aktach jest awaria światła, a na zdjęciu świeci się przycisk windy. Ktoś wpisał do akt nieprawdę.',
    run: () =>
      talk(`-: W aktach piszą o awarii oświetlenia. A na zdjęciu z tej samej nocy, piętro wyżej, świeci się przycisk windy.
-: Coś tu się nie zgadza. Jeśli nie było prądu, to winda też powinna być ciemna.
T: Nadbrzeżna 7. Pojadę tam i sam się rozejrzę.`),
  },
  {
    id: 'reka',
    k: ['akta', 'bezpiecznik'],
    n: 'Światło ktoś zgasił',
    t: 'Bezpieczniki są całe. Ktoś opuścił dźwignię, i to tylko dla czwartego i piątego piętra.',
  },
  {
    id: 'spotkanie',
    k: ['automat', 'domofon'],
    n: 'Byli umówieni',
    t: 'O 23.10 ofiara dzwoni do Halskiego. O 23.31 Halski wchodzi do budynku swoją kartą. A w aktach jest napisane, że przyjechał już po wszystkim.',
  },
  {
    id: 'dwoje',
    k: ['kroki', 'porecz'],
    n: 'Ktoś go zepchnął',
    t: 'Na górę weszły dwie osoby. Jedna próbowała złapać się poręczy, druga spokojnie zeszła na dół.',
  },
  {
    id: 'kobieta',
    k: ['rachunek', 'liscik'],
    n: 'Czekał na kobietę',
    t: 'Zamówił dwie herbaty, bo umówił się z kobietą, która podpisuje się literą W. Nie przyszła.',
  },
  {
    id: 'dzwignia',
    k: ['bezpiecznik', 'rekawiczka'],
    n: 'Światło zgasiła kobieta',
    t: 'Skrzynka wisi na czwartym piętrze, a Halski stał wtedy na piątym. Dźwignię opuścił ktoś w czarnych rękawiczkach. Potem wsiadł do windy.',
    run: () =>
      talk(`-: Dwie osoby weszły po schodach, a jedna zeszła. To się zgadza. Tylko nikt nie zapytał, kto jechał windą.
-: Ktoś jeszcze tam był. Ktoś, kto nosi rękawiczki i umie wyjść po cichu.`),
  },
  {
    id: 'wera',
    k: ['liscik', 'udzialy'],
    n: 'W. to Wera Halska',
    t: 'Podpis na akcie własności i litera na liściku są napisane tą samą ręką. Wera umówiła się z Wolskim, a trzy dni po jego śmierci dostała połowę firmy.',
  },
  {
    id: 'najemca',
    k: ['szuflada', 'kapelusz'],
    n: 'To samo nazwisko',
    t: 'W kapeluszu z mieszkania Nadii jest nazwisko Wolski. Na moim rachunku pod tuszem widać to samo.',
    run: () =>
      talk(`-: Wolskich jest w tym mieście kilkuset. Powtarzałem to sobie przez całą drogę.
-: Ale kapelusz na mnie pasował. I to już nie dawało mi spokoju.`),
  },
  {
    id: 'klient',
    k: ['sekretarka', 'karta'],
    n: 'Klientem jest córka',
    t: 'Klient wiedział, który stopień skrzypi. To Lena Wolska, córka ofiary. Ona mnie wynajęła.',
  },
  {
    id: 'spin',
    k: ['spinka', 'fotografia'],
    n: 'Spinka dyrektora',
    t: 'Następnego ranka Halskiemu brakuje spinki. Od siedmiu lat leży pod siódmym stopniem.',
  },
  {
    id: 'motyw',
    k: ['raport', 'automat'],
    n: 'Motyw',
    t: 'Wolski miał raport, który mógł zniszczyć firmę. Zadzwonił i uprzedził o tym Halskiego. Dwadzieścia minut później Halski był na miejscu.',
  },
  {
    id: 'cena',
    k: ['umowa', 'zgloszenie'],
    n: 'Za co zapłacili Nadii',
    t: 'Człowiek na schodach jeszcze żył i mówił. Zamiast go ratować, zrobili mu skan. Nadia to widziała i dostała za milczenie siedem lat z Markiem.',
  },
  {
    id: 'ja',
    k: ['kapelusz', 'echo'],
    n: 'To ja jestem ofiarą',
    t: 'Tomasz Wolski umarł na tych schodach. Ja jestem jego echem. Uruchomili mnie trzy tygodnie temu.',
    auto: 1,
    run: twist,
  },
  {
    id: 'glos',
    k: ['tasma', 'raport'],
    n: 'Nagranie potwierdza raport',
    t: 'Na taśmie Wolski sam mówi, z kim się spotka i dlaczego. Nikt już nie powie, że to był wypadek.',
  },
  // wnioski dodatkowe (extra): żadne zakończenie ich nie wymaga
  {
    id: 'dyktando',
    k: ['akta', 'dyzur'],
    n: 'Awarię ktoś podyktował',
    t: 'Awaria światła trafiła do akt przez telefon. Zadzwonił Halski, a dyżurny zapisał słowo w słowo. Nikt niczego nie sprawdzał.',
    extra: 1,
  },
  {
    id: 'protokol',
    k: ['dyzur', 'czek'],
    n: 'Kupiony protokół',
    t: 'Halski podyktował wpis, a następnego dnia wypisał czek na nazwisko dyżurnego. Pięć tysięcy za jedno zdanie w książce.',
    extra: 1,
  },
  {
    id: 'wyjazd',
    k: ['bilety', 'liscik'],
    n: 'Chciał ją zabrać ze sobą',
    t: 'Trzy bilety: dla niego, dla Leny i dla W. O 22.50 chciał jej to powiedzieć. Nie przyszła, więc poszedł sam na schody.',
    extra: 1,
  },
  {
    id: 'para',
    k: ['rekawiczka', 'prawa'],
    n: 'Rękawiczka Wery',
    t: 'Lewa leżała w windzie na Nadbrzeżnej, prawa w szufladzie Wery Halskiej. To jedna para.',
    extra: 1,
  },
  {
    id: 'kwiaty',
    k: ['lilie', 'udzialy'],
    n: 'Kwiaty od wspólniczki',
    t: 'Pierwsze lilie zamówiła 20 stycznia, tego samego dnia, w którym dostała połowę firmy. Od tamtej pory płaci co miesiąc.',
    extra: 1,
  },
  {
    id: 'jasno',
    k: ['znicz', 'zgloszenie'],
    n: 'Ktoś zapalił mu światło',
    t: 'Przed śmiercią prosił o światło i nikt mu go nie zapalił. Nadia o tym pamięta i teraz pali mu znicz na grobie.',
    extra: 1,
  },
  {
    id: 'numer212',
    k: ['notes', 'umowa'],
    n: 'Marek się nie zgodził',
    t: 'Marek jest na liście Wolskiego jako ostatni. Nadia podpisała umowę, bo powiedzieli jej, że on tego chciał.',
    extra: 1,
  },
];
async function twist() {
  snd.heart();
  await talk(`-: Na tabliczce stało: Tomasz Wolski. W kapeluszu to samo. Tomasz Wolski.
-: Spróbowałem przypomnieć sobie poprzednią zimę. Pamiętałem wszystko, dzień po dniu. Aż do tamtych schodów. Dalej nie było nic.
T: Uruchomiony dwadzieścia jeden dni temu.
-: Tyle samo mam to biuro. Dalej nie sięga żaden rachunek ani żadne moje wspomnienie.
-: To ja jestem tą kopią. Od rana szukam człowieka, który mnie zabił.`);
  snd.heart();
  G.f.ja = 1;
}
