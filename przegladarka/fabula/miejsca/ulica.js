const MIEJSCE_ULICA = {
  n: 'Ulica Nadbrzeżna',
  open: () => knows('prad'),
  start: UKLAD_ULICA.start,
  from: UKLAD_ULICA.from,
  enter: async () => {
    if (!G.f.ul) {
      G.f.ul = 1;
      await talk(`-: Nadbrzeżna. Rzekę dawno zasypali, została tylko nazwa i wilgoć w murach.
-: Bar, budka telefoniczna i brama z siódemką. Ktoś mógł coś widzieć albo słyszeć.`);
      lamp();
    }
  },
  hots: [
    {
      id: 'aut',
      l: 'Automat telefoniczny',
      ...UKLAD_ULICA.punkty.aut,
      run: async () => {
        if (!has('automat'))
          await talk(`-: Te stare automaty zapisują każde połączenie. Trzeba tylko mieć klucz serwisowy. Ja mam.
-: Coś w środku zaterkotało i wysunął się pasek papieru.`);
        await give('automat');
        await talk(`-: O 23.10 ktoś stąd zadzwonił na prywatny numer dyrektora Pamięci. Pół godziny później człowiek spadł ze schodów.
-: I jeszcze jedna rozmowa, dwie minuty przed północą. Z firmą Pamięć. Nikt nie zadzwonił po karetkę.`);
      },
    },
    {
      id: 'dom',
      l: 'Domofon',
      ...UKLAD_ULICA.punkty.dom,
      run: async () => {
        if (!has('domofon')) await talk(`-: Domofon ma własny rejestr. Najwyraźniej nikt o tym nie pamiętał, bo niczego nie skasowali.`);
        await give('domofon');
      },
    },
    {
      id: 'pla',
      l: 'Reklama Pamięci',
      ...UKLAD_ULICA.punkty.pla,
      run: async () => {
        await widok('reklama', 'Reklama Pamięci');
        await talk(`-: „Zostaw nam głos, twarz i trzy wspomnienia. Resztę uzupełnimy”. Tak robią echa, czyli kopie zmarłych.
-: Według prawa echo nie jest człowiekiem. Nie może podpisać umowy ani zeznawać w sądzie.`);
      },
    },
    {
      id: 'wit',
      l: 'Witryna baru',
      ...UKLAD_ULICA.punkty.wit,
      run: async () => {
        await widok('witryna', 'Witryna baru');
        await talk(`-: W środku kilka osób. Każda siedzi przy innym stoliku i żadna z nikim nie rozmawia.`);
      },
    },
    {
      id: 'gra',
      l: 'Napis na murze',
      ...UKLAD_ULICA.punkty.gra,
      hid: 1,
      run: async () => {
        await talk(`-: Prawie się starło, ale w świetle latarki da się odczytać: „Wolski miał rację”.
-: Ktoś to kiedyś napisał, a ktoś inny próbował zamalować. Ciekawe, w czym miał rację.`);
      },
    },
    { id: 'bar', l: 'Wejdź do baru', ...UKLAD_ULICA.punkty.bar, to: 'bar' },
    {
      id: 'bra',
      l: 'Brama numer 7',
      ...UKLAD_ULICA.punkty.bra,
      run: async () => {
        if (G.f.kod) setTimeout(() => go('schody'), 30);
        else
          await talk(`-: Zamek na kod, cztery cyfry. Nie będę tu stał do rana i zgadywał.
-: Barman z naprzeciwka pewnie zna ten kod. Oni zawsze znają.`);
      },
    },
    {
      id: 'sam',
      l: 'Samochód',
      ...UKLAD_ULICA.punkty.sam,
      wyjscie: 1,
      run: async () => {
        setTimeout(samochod, 50);
      },
    },
  ],
};
