const MIEJSCE_WILLA = {
  n: 'Willa Halskich',
  open: () => G.f.wera1,
  start: UKLAD_WILLA.start,
  hint: () => (!has('czek') || !has('prawa') ? 'Dziś nikogo nie ma w domu' : ''),
  enter: async () => {
    if (!G.f.wil) {
      G.f.wil = 1;
      await talk(`-: Wera siedziała w barze, a Halski w pracy. W domu nie było nikogo, ale światła się paliły.
-: Drzwi były otwarte. Pomyślałem, że Wera specjalnie ich nie zamknęła.`);
    }
  },
  hots: [
    {
      id: 'ww_por',
      l: 'Portret nad kominkiem',
      ...UKLAD_WILLA.punkty.ww_por,
      run: async () => {
        await widok('portret', 'Portret Wery');
        await talk(`-: Portret Wery, pewnie sprzed kilkunastu lat. Prawie się nie zmieniła.
-: W kominku ktoś palił papiery. Został tylko kawałek listu z podpisem „Tomek”.`);
        G.f.popiol = 1;
      },
    },
    {
      id: 'ww_slu',
      l: 'Zdjęcie ślubne',
      ...UKLAD_WILLA.punkty.ww_slu,
      run: async () => {
        G.f.slub = 1;
        await widok('zdj_slubne', 'Zdjęcie ślubne');
        await talk(`-: Halski się uśmiecha, a Wera patrzy gdzieś w bok.
-: Na ramce jest data ślubu, 12 czerwca. Dobrze wiedzieć.`);
      },
    },
    {
      id: 'ww_sej',
      l: 'Krzywo wiszący obraz',
      ...UKLAD_WILLA.punkty.ww_sej,
      run: async () => {
        if (has('czek')) {
          await talk(`-: W sejfie nic więcej nie ma. Obraz powiesiłem z powrotem.`);
          return;
        }
        await widok('sejf', 'Krzywo wiszący obraz');
        await talk(`-: Obraz wisiał krzywo, więc zajrzałem pod spód. Był tam sejf na cztery cyfry.
-: Wera mówiła, że jej mąż nie umie niczego schować. Miała rację.`);
        for (;;) {
          const c = await choose(
            [
              ['1701', 'a'],
              ['1801', 'b'],
              ['1206', 'c'],
              ['Zostaw sejf', 'x'],
            ],
            '-',
            'To pewnie jakaś data. Tylko która?',
          );
          if (c == 'x') return;
          if (c == 'c') break;
          snd.bad();
          await talk(
            c == 'a'
              ? `-: Nic z tego. Tej daty na pewno by tu nie ustawił.`
              : `-: Nie, jubileusz firmy to też nie to.`,
          );
        }
        snd.link();
        await talk(
          `-: Otworzył się. ${G.f.slub ? 'Data ślubu. Prawie każdy tak robi.' : 'Trochę zgadywałem. Dopiero potem zobaczyłem tę datę na zdjęciu ślubnym obok.'}`,
        );
        await give('czek');
        await talk(`-: Pieniędzy w sejfie nie było, tylko ta książeczka, otwarta akurat na tej stronie.
-: Wygląda na to, że Wera chciała, żebym ją znalazł.`);
      },
    },
    {
      id: 'ww_toa',
      l: 'Toaletka',
      ...UKLAD_WILLA.punkty.ww_toa,
      run: async () => {
        if (!has('prawa'))
          await talk(`-: Szminka, perfumy, perły. Te same perfumy czułem, kiedy z nią rozmawiałem.
-: W szufladzie na samym dnie leżała rękawiczka. Tylko jedna.`);
        await give('prawa');
        await talk(
          has('rekawiczka')
            ? `-: Prawa, z takiej samej skóry jak ta z windy. Lewą mam przy sobie.
-: Dziwne, że jej nie wyrzuciła. Muszę je porównać na tablicy.`
            : `-: Czarna, na prawą rękę. Lewej nigdzie nie ma. Ciekawe, gdzie ją zgubiła.`,
        );
      },
    },
    {
      id: 'ww_for',
      l: 'Fortepian',
      ...UKLAD_WILLA.punkty.ww_for,
      run: async () => {
        const c = await choose(
          [
            ['Zagraj', 'z'],
            ['Zostaw', 'o'],
          ],
          '-',
          'Fortepian był otwarty, na pulpicie leżały nuty.',
        );
        if (c == 'o') return;
        [62, 65, 69, 72].forEach((m, i) => setTimeout(() => snd.nuta(m), i * 260));
        await talk(`-: Zagrałem kawałek melodii, nawet nie patrząc w nuty.
-: ${knows('ja') ? 'To Wera go tego nauczyła. Pamiętam, jak siedzieli tu razem.' : 'Tylko że ja nigdy nie uczyłem się grać.'}`);
      },
    },
    {
      id: 'ww_tel',
      l: 'Telefon',
      ...UKLAD_WILLA.punkty.ww_tel,
      run: async () => {
        if (G.f.wilTel) {
          await talk(`-: Drugi raz już nie zadzwonił.`);
          return;
        }
        G.f.wilTel = 1;
        snd.ring();
        const c = await choose(
          [
            ['Odbierz i milcz', 'm'],
            ['Pozwól mu dzwonić', 'n'],
          ],
          '-',
          'Telefon zadzwonił akurat, kiedy koło niego przechodziłem.',
        );
        if (c == 'n') {
          await talk(`-: Dzwonił długo, w końcu przestał. Pewnie Halski sprawdzał, czy żona jest w domu.`);
          return;
        }
        await talk(`H: Wera? Nareszcie. Spaliłaś te jego listy?
H: Prosiłem cię o to siedem lat temu, a ty dalej je trzymałaś.
-: Nic nie powiedziałem.
H: Wera? Kto mówi?
-: Rozłączył się. Ciekawe, czyje to były listy.`);
        G.f.wilBil = 1;
      },
    },
    {
      id: 'ww_sto',
      l: 'Dwa kieliszki',
      ...UKLAD_WILLA.punkty.ww_sto,
      run: async () => {
        await talk(`-: Dwa kieliszki, ale piła tylko jedna osoba. Na drugim nie ma śladu szminki.
-: W barze też nalała dwa.`);
      },
    },
    {
      id: 'ww_okn',
      l: 'Drzwi na taras',
      ...UKLAD_WILLA.punkty.ww_okn,
      run: async () => {
        await widok('okno_willa', 'Widok z tarasu');
        await talk(`-: Stąd widać całe miasto. Nadbrzeżna jest na dole, tam, gdzie kiedyś płynęła rzeka.
-: Halski od siedmiu lat codziennie patrzy na ten dom.`);
      },
    },
    { id: 'ww_wyj', l: 'Wyjdź na ulicę', ...UKLAD_WILLA.punkty.ww_wyj, to: 'ulica' },
  ],
};
