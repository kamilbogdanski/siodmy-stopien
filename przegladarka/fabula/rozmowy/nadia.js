async function nadiaTalk() {
  if (G.f.wyzn) {
    if (has('znicz') && !G.f.nadiaZnicz) {
      G.f.nadiaZnicz = 1;
      await talk(`T: Byłem na cmentarzu. To pani pali mu znicze?
N: Ja. Prosił wtedy, żeby zapalić światło, a ja miałam tylko świeczkę i kazali mi ją zgasić.
N: Wiem, że jemu to już nic nie da. Ale mnie trochę lżej.`);
    }
    await talk(`N: Niech pan idzie na te schody i to skończy. Będę stała w drzwiach. Tym razem ich nie zamknę.`);
    return;
  }
  if (knows('cena')) {
    await nadiaConf();
    return;
  }
  if (G.f.nadiaPek) {
    await talk(`N: Już i tak za dużo powiedziałam. I niech pan nie zagląda za kredens.
-: Skoro mówi mi o tym drugi raz, to chyba chce, żebym tam zajrzał.${has('umowa') && !has('zgloszenie') ? '\nN: Tę umowę przyniósł mi Halski. Reszta dokumentów jest u nich, w archiwum.' : ''}`);
    return;
  }
  await talk(`N: Napije się pan herbaty? Marek też weźmie. To znaczy potrzyma filiżankę, on lubi ciepło.`);
  let k = 0;
  const crack = async (s) => {
    await talk(s);
    k++;
    if (k >= 2) G.f.nadiaPek = 1;
  };
  const r = await interro(
    'nadia',
    'N',
    [
      {
        t: 'Tamtej nocy spałam. Obudziły mnie dopiero syreny karetki.',
        p: `T: Jakie syreny? Karetki nikt nie wzywał.
N: To może mi się śniło.`,
        e: {
          kapelusz: () =>
            crack(`T: Ten kapelusz należał do ofiary. Skąd się wziął na pani wieszaku?
N: Leżał na schodach. Nie mogłam go tak zostawić, padało przez okno.
T: Czyli pani wyszła na klatkę. Czyli pani nie spała.`),
          automat: () =>
            crack(`T: Dwie minuty przed północą ktoś zadzwonił z budki do Pamięci. Do nich, a nie na pogotowie.
N: Tylko ten numer miałam. Wisiał na lodówce. Trzęsły mi się ręce, nie myślałam o niczym innym.`),
        },
      },
      {
        t: 'Światło zgasło w całym domu. Była burza, a instalacja jest stara.',
        p: `T: W całym domu? W windzie też?
N: Nie wiem, ja windą nie jeżdżę.`,
        e: {
          bezpiecznik: () =>
            crack(`T: Bezpieczniki są całe. Ktoś opuścił dźwignię, i to tylko dla czwartego i piątego piętra.
N: Słyszałam ten zgrzyt. Myślałam, że to dozorca.
T: Dozorca? Za dwadzieścia dwunasta w nocy?
N: Wiem, jak to brzmi. Chciałam, żeby to był dozorca.`),
          foto: () =>
            crack(`T: Na zdjęciu świeci się winda. Prąd był.
N: On też tak patrzył. Każdy drobiazg zauważył, a człowieka obok nie.`),
        },
      },
      {
        t: 'Nikogo obcego nie widziałam. Miałam zamknięte drzwi.',
        p: `T: A kogoś znajomego?
-: Zaczęła poprawiać serwetę, chociaż leżała równo.
N: Niech mnie pan nie łapie za słowa.`,
        e: {
          domofon: () =>
            crack(`T: 23.31, karta dyrekcji. Halski był w tym domu, zanim ktokolwiek spadł.
N: Niech pan nie mówi tego nazwiska przy Marku. On się wtedy zacina.`),
          spinka: () =>
            crack(`T: To leżało pod siódmym stopniem.
N: Schowaj to. Szybko, zanim Marek zobaczy.
-: Powiedziała do mnie na „ty”. Chyba nawet tego nie zauważyła.`),
        },
      },
      {
        t: 'Marek jest chory. Nic nie pamięta. Proszę go nie męczyć.',
        p: `T: Marek jest echem, pani Nadio.
N: Marek jest moim mężem. A co tam jest w papierach, to mnie nie obchodzi.`,
      },
    ],
    () => G.f.nadiaPek,
  );
  if (r == 'ok')
    await talk(`-: Usiadła. Pierwszy raz, odkąd przyszedłem, nic nie poprawiała i nic nie nalewała.
N: Podpisałam coś, czego nie powinnam. Niech pan zapyta Marka o kroki. Tego mu nie zablokowali.
N: I proszę nie zaglądać za kredens.`);
  else if (r == 'out')
    await talk(`N: Wystarczy już. Niech pan pije, bo wystygnie.
-: Tyle że nic mi nie nalała. Muszę wrócić z czymś, czemu nie będzie mogła zaprzeczyć.`);
}
async function nadiaConf() {
  await talk(`T: O 00.09 był przytomny. O 00.14 zrobili mu skan. O 00.31 zmarł. A o 00.40 pani podpisała umowę.
-: Nie zaprzeczyła. Postawiła przede mną filiżankę i tym razem nalała herbaty.
N: Usłyszałam, jak spadł. Wyszłam ze świeczką. Leżał na półpiętrze i prosił, żeby zapalić światło.
N: Pobiegłam do budki, bo w domu nie mieliśmy jeszcze telefonu. Miałam tylko numer do nich, bo Marek był tam na miesiąc próbny.
N: Przyjechali bardzo szybko. Pomyślałam: dzięki Bogu. A oni zaczęli rozkładać kable.
T: A Halski?
N: Stał na schodach, w ciemności. Był tam już wcześniej. Zapytał, czy chcę, żeby Marek został na dłużej.
N: I ja powiedziałam, że tak. Tamten jeszcze oddychał, a ja powiedziałam, że tak.`);
  const c = await choose([
    ['„Mógł przeżyć. Wystarczyło zadzwonić po karetkę.”', 'z'],
    ['„To nie pani go zepchnęła.”', 'w'],
    ['Wypij herbatę i nic nie mów', 'm'],
  ]);
  G.f.nadiaO = c;
  await talk(
    {
      z: `N: Wiem. Myślę o tym każdej nocy.`,
      w: `N: Nie ja. Ale zamknęłam drzwi i nikomu nic nie powiedziałam.`,
      m: `-: Wsypała mi dwie kostki cukru, nie pytając. Pamiętała, jak on pił.`,
    }[c],
  );
  await talk(`N: Powiem to każdemu, komu trzeba. Nawet jeśli mi potem zabiorą Marka.
M: Nadiu, ja wszystko słyszę.
N: Wiem, kochany. Chciałam, żebyś słyszał.`);
  G.f.wyzn = 1;
}
async function playTape() {
  G.f.tape = 1;
  await talk(`-: Włożyłem kasetę. Najpierw szum, brzęk szkła, gdzieś w tle szafa grająca. A potem odezwał się mój głos.
G: Lenko. Jeśli tego słuchasz, to znaczy, że nie wróciłem do domu. Przepraszam.
G: Dzwoniłem do Halskiego, zaraz tu będzie. Oddam mu raport i powiem, że kopię ma już prokurator. Nie ma. Nagrałem ją tutaj, na drugiej stronie.
G: Oni kopiują ludzi i nikogo nie pytają. Mnie pewnie też kiedyś skopiują. Jak go spotkasz, bądź dla niego miła. On nie będzie wiedział, że to nie ja.
G: I niech ktoś w końcu naprawi ten siódmy stopień.
-: Nagranie się skończyło, a taśma dalej szumiała. Długo nikt jej nie wyłączył.`);
}
