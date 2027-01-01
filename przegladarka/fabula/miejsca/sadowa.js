const MIEJSCE_SADOWA = {
  n: 'Sadowa 12, mieszkanie 3',
  open: () => has('klucze'),
  start: UKLAD_SADOWA.start,
  hint: () => (lenaNaSadowej() ? 'Pali się światło' : !has('bilety') || !has('notes') ? 'Klucz pasuje' : ''),
  enter: async () => {
    if (!G.f.sad) {
      G.f.sad = 1;
      await talk(`-: Zamek się zacinał, więc pchnąłem drzwi ramieniem i puściły.
-: Światło zapaliłem od razu, chociaż włącznik jest w dziwnym miejscu, za szafą.
-: Dopiero wtedy pomyślałem, że przecież nigdy tu nie byłem.`);
    }
  },
  npcs: () => (lenaNaSadowej() ? [{ id: 'lena', ...UKLAD_SADOWA.postacie.lena, l: 'Lena', run: lenaSadowa }] : []),
  hots: [
    {
      id: 'ss_mia',
      l: 'Kreski na framudze',
      ...UKLAD_SADOWA.punkty.ss_mia,
      run: async () => {
        await talk(`-: Ktoś tu mierzył dziecko. Przy każdej kresce jest wiek.
-: Ostatnia ma podpis „czternaście lat”. ${G.f.lena0 ? 'Lena miała tyle, kiedy zginął jej tata.' : 'Potem już nikt tego nie robił.'}`);
      },
    },
    {
      id: 'ss_wal',
      l: 'Walizka przy drzwiach',
      ...UKLAD_SADOWA.punkty.ss_wal,
      run: async () => {
        if (!has('bilety'))
          await talk(`-: Walizka była spakowana. Jego koszule, sweter dla dziewczynki, nowy kostium kąpielowy z metką.
-: W bocznej kieszeni znalazłem kopertę z biletami.`);
        await give('bilety');
        await talk(`-: Rano mieli jechać nad morze. On, jego córka i ktoś jeszcze.
-: W jedną stronę, czyli nie zamierzał wracać.`);
      },
    },
    {
      id: 'ss_lus',
      l: 'Lustro pod prześcieradłem',
      ...UKLAD_SADOWA.punkty.ss_lus,
      run: async () => {
        const c = await choose(
          [
            ['Zdejmij prześcieradło', 'z'],
            ['Nie ruszaj', 'n'],
          ],
          '-',
          'Lustro jest zasłonięte prześcieradłem. Tak się robi, kiedy ktoś w domu umrze.',
        );
        await talk(
          c == 'n'
            ? `-: Zostawiłem je tak, jak było.`
            : knows('ja')
              ? `-: Zobaczyłem w lustrze Tomasza Wolskiego. Codziennie się tu golił i wiązał krawat.
-: Zasłoniłem je z powrotem.`
              : `-: Tylko ja, przemoczony i niewyspany.
-: Miałem wrażenie, że już kiedyś stałem przed tym lustrem.`,
        );
      },
    },
    {
      id: 'ss_sto',
      l: 'Dwa kubki',
      ...UKLAD_SADOWA.punkty.ss_sto,
      run: async () => {
        await talk(`-: Dwa kubki, biały i czerwony. W białym zaschła herbata.
-: Usiadłem na chwilę na krześle przy oknie. Od razu wiedziałem, że lekko się kiwa.`);
      },
    },
    {
      id: 'ss_biu',
      l: 'Maszyna do pisania',
      ...UKLAD_SADOWA.punkty.ss_biu,
      run: async () => {
        await talk(`-: W maszynie została kartka. „Szanowny Panie Prokuratorze” i dalej nic.
-: ${has('tasma') ? 'Na taśmie mówił, że prokurator jeszcze nic nie ma. Zdążył napisać tylko tyle.' : 'Chciał coś zgłosić, ale nie skończył.'}`);
      },
    },
    {
      id: 'ss_not',
      l: 'Notes pod lampą',
      ...UKLAD_SADOWA.punkty.ss_not,
      hid: 1,
      run: async () => {
        if (!has('notes'))
          await talk(`-: Pod lampą leżał notes. Bez latarki bym go nie zauważył, bo ma taki sam kolor jak blat.`);
        await give('notes');
        await talk(`-: Na końcu listy jest Marek, mąż Nadii. Nikt go nie zapytał, czy chce zostać echem.
-: Wolski chciał jej o tym powiedzieć, ale nie zdążył.`);
      },
    },
    {
      id: 'ss_row',
      l: 'Czerwony rower',
      ...UKLAD_SADOWA.punkty.ss_row,
      run: async () => {
        await talk(`-: Czerwony rower dziecięcy. Na kierownicy brakuje dzwonka.
-: ${knows('ja') ? 'To rower Leny. Pamiętam, jak ten dzwonek odkręcałem. To znaczy jak on odkręcał.' : 'Ktoś go odkręcił, został po nim ślad.'}`);
      },
    },
    {
      id: 'ss_loz',
      l: 'Dziecięce łóżko',
      ...UKLAD_SADOWA.punkty.ss_loz,
      run: async () => {
        await talk(`-: Dziecięce łóżko. Miś dalej leży na poduszce, a pościel jest równo zaścielona.`);
      },
    },
    {
      id: 'ss_rys',
      l: 'Rysunki',
      ...UKLAD_SADOWA.punkty.ss_rys,
      run: async () => {
        await widok('rysunki', 'Rysunki Leny');
        await talk(`-: Dwa rysunki z podpisem „Lena”. Ona i tata nad morzem.
-: Nawet na plaży narysowała go w kapeluszu.`);
      },
    },
    {
      id: 'ss_okn',
      l: 'Okno',
      ...UKLAD_SADOWA.punkty.ss_okn,
      run: async () => {
        await widok('okno_sadowa', 'Widok z okna');
        await talk(`-: Za oknem przystanek i stary kasztan. Zwykły widok.
-: ${knows('ja') ? 'Stawał tu co rano i patrzył, czy Lena zdążyła na tramwaj.' : 'Nie wiem czemu, ale zrobiło mi się smutno.'}`);
      },
    },
    { id: 'ss_wyj', l: 'Zejdź na ulicę', ...UKLAD_SADOWA.punkty.ss_wyj, to: 'ulica' },
  ],
};
// Lena siedzi tu po pierwszej rozmowie w biurze, dopóki z nią nie pogadasz
const lenaNaSadowej = () => G.f.lena0 && !G.f.lenaS;
async function lenaSadowa() {
  G.f.lenaS = 1;
  await talk(`-: W mieszkaniu była Lena. Stała przy stole, jeszcze w płaszczu.
L: Skąd pan ma klucze?
T: Z komisariatu. Leżały w depozycie.
L: Nikt mi nie powiedział, że tam są. Jakiś policjant wtedy zadzwonił, ale nic nie powiedział i się rozłączył.
L: Po śmierci taty zabrała mnie ciotka. Ale czynsz płacimy do dziś. Nie umiem tego mieszkania oddać.`);
  if (has('bilety'))
    await talk(`T: Wiedziała pani, że mieliście wyjechać?
L: Tak, nad morze. Tata obiecał. Tylko nie wiem, po co kupił trzy bilety.
-: Domyślałem się, ale nic jej nie powiedziałem.`);
  const c = await choose(
    [
      ['„Które krzesło było jego?”', 'k'],
      ['„Proszę usiąść. Zrobię herbatę.”', 'h'],
      ['„Powinna pani to mieszkanie sprzedać.”', 's'],
    ],
    'L',
    'I co, znalazł pan coś?',
  );
  if (c == 'h') G.f.lenaPlus = 1;
  await talk(
    {
      k: `L: To przy oknie. Kiwał się na nim, aż się całe rozchwiało.
-: Właśnie na nim trzymałem rękę.`,
      h: `-: Wyjąłem czajnik z szafki, a herbatę z puszki po kawie.
L: Skąd pan wiedział, że jest w puszce po kawie?
T: Nie wiem. Tak jakoś.
-: Wypiliśmy tę herbatę prawie bez słowa. Ale było miło.`,
      s: `L: Wiem. Ciotka też mi to mówi.
L: Ale nowi lokatorzy zamalują te kreski na framudze. A tylko tyle mi po nim zostało.`,
    }[c],
  );
  await talk(
    knows('ja')
      ? `L: Jak pan będzie wychodził, trzeba mocno pociągnąć drzwi, bo się zacinają.
T: Tak, pamiętam.
L: No tak. Pan przecież pamięta.`
      : `L: Jak pan będzie wychodził, trzeba mocno pociągnąć drzwi, bo się zacinają.
T: Już zauważyłem.
-: Popatrzyła na mnie uważnie, ale nic więcej nie powiedziała.`,
  );
}
