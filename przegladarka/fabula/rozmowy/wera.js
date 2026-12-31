async function weraBiuro() {
  await fade(1);
  snd.door();
  hero.at(-21, -14.5, 0, 0);
  hero.face(-31, -18);
  G.f.weraTu = 1;
  refresh();
  await wait(300);
  await fade(0);
  const w = npcs.find((n) => n.id == 'wera');
  if (w) focus = w.f.o.position;
  snd.cine('lighter');
  await talk(`-: Nie zdążyłem wyjść. W drzwiach stała kobieta w czarnym kostiumie. Kapelusz zasłaniał jej pół twarzy.
W: Pan już wychodzi? Szkoda. Właśnie zebrałam się na odwagę, żeby zapukać.
T: Nie słyszałem pukania.
W: Bo jeszcze nie zapukałam.
-: Podniosła głowę i zamilkła. Patrzyła na mnie tak, jak się patrzy na kogoś, kogo dawno się pożegnało.
W: Przepraszam. Ma pan ogień?`);
  const c = await choose([
    ['Podaj jej ogień', 'o'],
    ['„Kim pani jest?”', 'k'],
    ['„Biuro jest zamknięte.”', 'z'],
  ]);
  await talk(
    {
      o: `-: Zapaliła. Ręka w czarnej rękawiczce nawet jej nie drgnęła. Moja tak.`,
      k: `W: Kimś, kto dobrze płaci. Wystarczy panu imię? Wera.`,
      z: `W: Dla mnie zrobi pan wyjątek. Wszyscy robią.`,
    }[c],
  );
  await talk(`W: Dam panu dwa razy tyle, ile dostał pan za sprawę sto czternaście. Za to, żeby pan jej nie ruszał.
T: Skąd pani wie, nad czym pracuję?
W: To małe miasto, a ja źle sypiam. Tamten człowiek nie żyje, a pan jeszcze tak. Niech to tak zostanie.`);
  const k = await choose(
    [
      ['Weź kopertę', 'b'],
      ['Oddaj kopertę', 'o'],
    ],
    'W',
    'To jak, umawiamy się?',
  );
  if (k == 'b') G.f.weraKasa = 1;
  await talk(
    {
      b: `-: Wziąłem. Niczego jej nie obiecałem, a czynsz sam się nie zapłaci.
W: Rozsądny człowiek. Tacy żyją najdłużej.`,
      o: `W: Uczciwy. Znałam już jednego uczciwego.
T: I co się z nim stało?
W: Spadł.`,
    }[k],
  );
  await talk(`W: Gdyby zmienił pan zdanie, wieczorami siedzę w barze „Pod Zerem”. Mam na imię Wera.
-: Wyszła, ale zapach perfum został. Znałem go. Nie miałem pojęcia skąd.`);
  G.f.wera0 = 1;
  delete G.f.weraTu;
}
async function weraBar() {
  if (knows('ja') && !G.f.wera2) {
    await weraJa();
    return;
  }
  if (!G.f.wera1) {
    G.f.wera1 = 1;
    await talk(`-: Siedziała w rogu, tam gdzie wcześniej tamta dziewczyna. Przed nią stały dwa kieliszki, jeden pełny.
W: Niech pan siada. Ten drugi jest dla pana.
T: W pracy nie piję.
W: On też nie pił. Zamawiał herbatę. W barze, wyobraża pan sobie?`);
    const c = await choose([
      ['„Kim on dla pani był?”', 'k'],
      ['„Kogo się pani boi?”', 'b'],
      ['„Mówi pani o nim, a patrzy na mnie.”', 'p'],
    ]);
    await talk(
      {
        k: `W: Jedynym mężczyzną, który niczego ode mnie nie chciał. Nie mogłam tego znieść.`,
        b: `W: Swojego męża. I poranków.`,
        p: `W: Bo jest pan do niego podobny. Nie, to złe słowo. Niech pan o tym zapomni.`,
      }[c],
    );
    await talk(`W: Coś panu powiem i nie wezmę za to ani grosza. W Pamięci, w gabinecie za szybą, stoi biurko. Drugą szufladę trzeba mocno pociągnąć. Mój mąż nie umie niczego schować.
T: Pani mężem jest Halski?
W: Na papierze. Od siedmiu lat już tylko na papierze.
-: Podała mi własnego męża na tacy. Powinienem był zapytać, dlaczego.`);
    return;
  }
  if (G.f.weraWyzn) {
    await talk(`W: Moja propozycja jest aktualna. Janusz nie umie czekać. Ja umiem.`);
    return;
  }
  if (!knows('ja')) {
    await talk(`W: Był pan już w gabinecie? Druga szuflada. Niech pan pociągnie, jakby był pan na kogoś zły.`);
    return;
  }
  if (!has('liscik') && !has('rekawiczka') && !has('udzialy')) {
    await talk(`W: Znowu na mnie patrzysz, jakbym coś ukrywała.
-: Mówiła o wszystkich, tylko nie o sobie. Muszę sprawdzić, gdzie była tamtej nocy.`);
    return;
  }
  await weraInter();
}
async function weraJa() {
  G.f.wera1 = G.f.wera2 = 1;
  await talk(`W: Już wiesz. Poznaję po tym, jak trzymasz kapelusz.
T: Znała pani Wolskiego.
W: Tomka. Pracował u mojego męża, a ja się nudziłam. Tak się zaczęło. A potem przestałam się nudzić.
W: Kiedy weszłam do twojego biura, o mało nie uciekłam. Ten sam głos. Te same ręce.
-: Poprawiła mi kołnierz. Pamiętałem ten gest. Nie, to on go pamiętał.
W: Janusz go zabił. Oddaj go prokuratorowi, a ja dopilnuję, żeby nikt cię nie wyłączył. Wyjedziemy gdzieś, gdzie nie pada.`);
  const c = await choose([
    ['„Brzmi pięknie.”', 'y'],
    ['„On na panią czekał. Przy tamtym stoliku.”', 'n'],
    ['Odsuń jej rękę', 'o'],
  ]);
  G.f.weraO = c;
  await talk(
    {
      y: `W: Bo jest piękne. Tylko nie pytaj za dużo.`,
      n: `-: Pierwszy raz spuściła wzrok.
W: Wiem. Zawsze przychodził za wcześnie.`,
      o: `W: On też tak robił. Na początku.`,
    }[c],
  );
  await talk(`-: Chciałem jej wierzyć. I właśnie to mnie zaniepokoiło.`);
}
async function weraInter() {
  await talk(`T: Mam jeszcze kilka pytań. O tamtą noc.
W: Pytaj, kochany. Najwyżej skłamię.`);
  const r = await interro(
    'wera',
    'W',
    [
      {
        t: 'Tamtej nocy byłam w domu. Janusz wrócił nad ranem i od razu poszedł spać.',
        p: `T: Kto to może potwierdzić?
W: Książka. Kiepskie alibi, wiem.`,
        e: {
          prawa: async () => {
            G.f.weraA = 1;
            await talk(`T: Znalazłem to u pani w domu.${has('rekawiczka') ? ' Lewa leżała w windzie na Nadbrzeżnej.' : ' Tylko jedną, bez pary.'}
W: Byłeś w mojej sypialni? Mogłeś chociaż powiedzieć, sama bym cię zaprosiła.
T: Gdzie pani zgubiła drugą?
W: Trzeba było tę też wyrzucić.`);
          },
          rekawiczka: async () => {
            G.f.weraA = 1;
            await talk(`T: To pani rękawiczka. Leżała za listwą windy przy Nadbrzeżnej, na piątym piętrze.
-: Spojrzała na swoje dłonie, jakby chciała je policzyć.
W: Siedem lat szukałam drugiej takiej pary.`);
          },
        },
      },
      {
        t: 'Nie byłam z nim umówiona. Nie wiedziałam nawet, że siedzi wtedy w tym barze.',
        p: `T: A skąd pani wie, że siedział w barze?
W: Od ciebie. Sam mówiłeś.
-: Nie mówiłem.`,
        e: {
          bilety: async () => {
            G.f.weraB = 1;
            await talk(`T: Kupił trzy bilety nad morze. Dla siebie, dla Leny i dla pani.
W: Trzy? Czyli to chciał mi wtedy powiedzieć w tym barze.
T: To jednak byliście umówieni.
-: Pierwszy raz tego wieczoru nie wiedziała, co powiedzieć.`);
          },
          liscik: async () => {
            G.f.weraB = 1;
            await talk(`T: „Dziś, 22.50, przy oknie. W.” I ślad szminki. Ten sam kolor co dzisiaj.
W: Szmince jestem wierna. To już coś.`);
          },
          rachunek: async () => {
            G.f.weraB = 1;
            await talk(`T: Zamówił dwie herbaty. Druga była dla pani.
W: Nie znoszę herbaty. On zawsze o tym zapominał.`);
          },
        },
      },
      {
        t: 'Nic na jego śmierci nie zyskałam. Straciłam go tak samo jak wszyscy.',
        p: `T: Wszyscy to znaczy kto?
W: Córka. Barman. Może trzy osoby. Nie był lubiany, był uczciwy.`,
        e: {
          lilie: async () => {
            G.f.weraC = 1;
            await talk(`T: Od siedmiu lat wysyła pani kwiaty na jego grób. Pierwsze trzy dni po śmierci.
W: To chyba nic złego?
T: Dokładnie wtedy dostała pani połowę firmy.
W: Miałam wyrzuty sumienia. Zadowolony?`);
          },
          udzialy: async () => {
            G.f.weraC = 1;
            await talk(`T: Trzy dni później dostała pani połowę firmy. W podziękowaniu.
W: Janusz był mi wdzięczny.
T: Za co?
W: Za milczenie. Wiesz, ile kosztuje kobieta, która umie milczeć?`);
          },
        },
      },
      {
        t: 'Na tej klatce światło gasło co tydzień. To stary dom.',
        p: `T: Często pani tam bywała?
W: Raz albo dwa.`,
        e: {
          bezpiecznik: async () => {
            G.f.weraA = 1;
            await talk(`T: Bezpieczniki są całe. Ktoś opuścił dźwignię na czwartym piętrze. Pani mąż stał wtedy na piątym.
W: No proszę. Siedem lat i nikt na to nie wpadł.`);
          },
          rekawiczka: async () => {
            G.f.weraA = 1;
            await talk(`T: Na pani rękawiczce jest kurz ze skrzynki bezpieczników. Tylko na palcach.
W: Trzeba było ją wyrzucić. Ale była droga.`);
          },
        },
      },
    ],
    () => [G.f.weraA, G.f.weraB, G.f.weraC].filter(Boolean).length >= 2,
  );
  if (r != 'ok') {
    if (r == 'out') await talk(`W: Zmęczyłeś mnie, kochany. Wróć, jak będziesz miał coś więcej niż przeczucia.`);
    return;
  }
  await talk(`-: Zgasiła papierosa, chociaż dopiero go zapaliła.
W: Janusz miał go tylko nastraszyć. Tak mi powiedział. Zgaś światło, Wero, po ciemku ludzie szybciej się zgadzają.
W: Więc zgasiłam. Usłyszałam, jak spada, i wsiadłam do windy. Nawet nie spojrzałam w dół.
T: I wzięła pani za to połowę firmy.
W: Żeby kiedyś zabrać mu drugą. Zeznam przeciwko niemu, a ty dorzucisz resztę. Firma będzie moja i nikt nie wyłączy żadnego echa. Ani męża tej biednej Nadii, ani ciebie.
W: Musisz tylko zapomnieć o jednej dźwigni.
-: Najgorsze było to, że naprawdę miałem ochotę zapomnieć.`);
  G.f.weraWyzn = 1;
}
