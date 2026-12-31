const MIEJSCE_CMENTARZ = {
  n: 'Cmentarz za torami',
  open: () => knows('ja'),
  start: UKLAD_CMENTARZ.start,
  hint: () => (!has('lilie') || !has('znicz') ? 'Leży tam ktoś, kogo znam' : ''),
  enter: async () => {
    if (!G.f.cme) {
      G.f.cme = 1;
      await talk(`-: Znalazłem ten cmentarz w spisie, zaraz za torami.
-: Przyjechałem zobaczyć grób człowieka, którego pamiętam jako siebie. Dziwne uczucie.`);
    }
  },
  npcs: () => (kaniaNaCmentarzu() ? [{ id: 'kania', ...UKLAD_CMENTARZ.postacie.kania, l: 'Sierżant Kania', run: kaniaGrob }] : []),
  hots: [
    {
      id: 'cc_gro',
      l: 'Grób Tomasza Wolskiego',
      ...UKLAD_CMENTARZ.punkty.cc_gro,
      run: async () => {
        if (G.f.grob) {
          await talk(`-: Tomasz Wolski, siedemnasty stycznia. Postałem tu jeszcze chwilę.`);
          return;
        }
        G.f.grob = 1;
        await talk(`-: Tomasz Wolski, siedemnasty stycznia. Więcej na kamieniu nie ma.
-: Pamiętam jego dzieciństwo, jego ślub i narodziny Leny. A to on tu leży, nie ja.`);
        const c = await choose([
          ['Zdejmij kapelusz', 'k'],
          ['„Znajdę go. Tego, który cię zepchnął.”', 'o'],
          ['„Zajmę się Leną.”', 'w'],
        ]);
        G.f.grobO = c;
        await talk(
          {
            k: `-: Zdjąłem kapelusz i stałem tak kilka minut. Zmokłem, ale nie chciało mi się jeszcze iść.`,
            o: `-: Powiedziałem to na głos. Głupio mówić do kamienia, ale poczułem się lepiej.`,
            w: `-: Nie wiem, czy ona tego chce. Ale chciałem mu to obiecać.`,
          }[c],
        );
      },
    },
    {
      id: 'cc_lil',
      l: 'Białe lilie',
      ...UKLAD_CMENTARZ.punkty.cc_lil,
      run: async () => {
        if (!has('lilie'))
          await talk(`-: Kwiaty były świeże, najwyżej kilkudniowe. Przy wazonie leżał kartonik z kwiaciarni.`);
        await give('lilie');
        await talk(`-: Ktoś od siedmiu lat co miesiąc zamawia mu lilie. Rachunek płaci W. H.
-: ${G.f.wera1 ? 'Wera Halska. Pierwsze zamówiła trzy dni po jego śmierci.' : 'Pierwsze zamówienie jest z trzeciego dnia po jego śmierci.'}`);
      },
    },
    {
      id: 'cc_zni',
      l: 'Znicz z karteczką',
      ...UKLAD_CMENTARZ.punkty.cc_zni,
      hid: 1,
      run: async () => {
        if (!has('znicz'))
          await talk(`-: Dopiero z latarką zobaczyłem, że na zniczu jest przyklejona karteczka.`);
        await give('znicz');
        await talk(`-: Litera N to pewnie Nadia.
-: Musi tu często przychodzić, bo znicz jest nowy.`);
      },
    },
    {
      id: 'cc_kap',
      l: 'Kaplica',
      ...UKLAD_CMENTARZ.punkty.cc_kap,
      run: async () => {
        await talk(`-: Kaplica jest zamknięta, ale w środku się świeci. Zapukałem, nikt nie otworzył.`);
      },
    },
    {
      id: 'cc_law',
      l: 'Ławka',
      ...UKLAD_CMENTARZ.punkty.cc_law,
      run: async () => {
        await talk(`-: Na oparciu ktoś wyciął scyzorykiem „Lena”. Pewnie siedziała tu, jak była młodsza.`);
      },
    },
    {
      id: 'cc_sas',
      l: 'Sąsiedni grób',
      ...UKLAD_CMENTARZ.punkty.cc_sas,
      run: async () => {
        await talk(`-: Helena Zaremba. Pod nazwiskiem jest tabliczka firmy Pamięć.${has('notes') ? '\n-: Była na liście w notesie, numer dwieście dziewięć. Jej też nikt nie zapytał o zgodę.' : '\n-: Ktoś ma w domu jej echo. A na grób chyba nikt już nie przychodzi.'}`);
      },
    },
    { id: 'cc_wyj', l: 'Wróć na ulicę', ...UKLAD_CMENTARZ.punkty.cc_wyj, to: 'ulica' },
  ],
};
