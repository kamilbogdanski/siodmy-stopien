const MIEJSCE_SCHODY = {
  n: 'Klatka schodowa, czwarte piętro',
  open: () => G.f.kod,
  start: UKLAD_SCHODY.start,
  from: UKLAD_SCHODY.from,
  hint: () => (G.f.halski && G.f.wyzn ? 'Tu wszystko się wyjaśni' : ''),
  enter: async () => {
    if (!G.f.sch) {
      G.f.sch = 1;
      await talk(`-: To tutaj. Czwarte piętro, wyżej piąte. Spadł gdzieś pomiędzy.
-: Minęło siedem lat, a kredę na półpiętrze dalej widać.`);
    }
  },
  hots: [
    {
      id: 'bez',
      l: 'Skrzynka bezpieczników',
      ...UKLAD_SCHODY.punkty.bez,
      run: async () => {
        await give('bezpiecznik');
        await talk(`-: Przy awarii bezpieczniki byłyby spalone. A te są całe. Ktoś po prostu opuścił dźwignię.
-: Czwarte i piąte piętro mają osobną. Trzeba było wiedzieć, którą wybrać.`);
      },
    },
    {
      id: 'kre',
      l: 'Obrys kredą',
      ...UKLAD_SCHODY.punkty.kre,
      run: async () => {
        if (G.f.halski && G.f.wyzn) {
          finale();
          return;
        }
        await zoom('kreda');
        await widok('okno_schody', 'Widok z półpiętra');
        await talk(`-: Leżał twarzą do okna. Stąd widać dach naprzeciwko i kawałek nieba.
-: ${knows('ja') ? 'Położyłem dłoń w obrysie dłoni. Pasowała co do milimetra.' : 'Przyłożyłem but do obrysu. Ten sam rozmiar. No cóż, popularny.'}`);
      },
    },
    {
      id: 'por',
      l: 'Ślady pod poręczą',
      ...UKLAD_SCHODY.punkty.por,
      hid: 1,
      run: async () => {
        await give('porecz');
        await talk(`-: Kto się potknie, łapie poręcz z góry. A te rysy są od spodu, od zewnątrz.
-: On już wisiał za barierką i próbował się utrzymać. Nie udało mu się.`);
      },
    },
    {
      id: 'spi',
      l: 'Coś błyszczy pod stopniem',
      ...UKLAD_SCHODY.punkty.spi,
      hid: 1,
      run: async () => {
        await give('spinka');
        await talk(`-: To jest ten stopień, który skrzypi. W szparze pod nim leżała spinka do mankietu.
-: Ma znak firmy Pamięć. Ktoś ją tu zgubił i chyba nawet nie zauważył.`);
      },
    },
    {
      id: 'win',
      l: 'Winda na piątym',
      ...UKLAD_SCHODY.punkty.win,
      run: async () => {
        await talk(`-: Winda jest na osobnym obwodzie. Dlatego świeciła się wtedy, kiedy na klatce było ciemno.`);
      },
    },
    {
      id: 'rek',
      l: 'Coś za listwą windy',
      ...UKLAD_SCHODY.punkty.rek,
      hid: 1,
      run: async () => {
        await give('rekawiczka');
        await talk(`-: Za listwą przy drzwiach windy utknęła rękawiczka. Damska, z cienkiej skóry, droga.
-: Palce ma szare od kurzu. Reszta jest czysta. Ktoś dotknął w niej tylko jednej rzeczy.`);
      },
    },
    { id: 'd14', l: 'Lokal 14', ...UKLAD_SCHODY.punkty.d14, to: 'm14' },
    { id: 'wyj', l: 'Zejdź na ulicę', ...UKLAD_SCHODY.punkty.wyj, to: 'ulica' },
  ],
};
