const MIEJSCE_LAB = {
  n: 'Pamięć, archiwum',
  open: () => has('karta'),
  start: UKLAD_LAB.start,
  hint: () => (knows('ja') && !G.f.halski ? 'Halski czeka na ciebie' : ''),
  enter: async () => {
    if (!G.f.lab) {
      G.f.lab = 1;
      await talk(`-: Karta Leny zadziałała od razu. W środku było zimno i cicho, tylko szumiały wentylatory.
-: Na środku stoi fotel do skanowania. W szafach pod ścianą trzymają ludzi, a raczej to, co z nich zapisano.`);
    } else if (knows('ja') && !G.f.halski) await halskiScene();
  },
  npcs: () => (G.f.halski ? [{ id: 'halski', ...UKLAD_LAB.postacie.halski, l: 'Halski', run: halskiTalk }] : []),
  hots: [
    {
      id: 'ter',
      l: 'Pulpit archiwum',
      ...UKLAD_LAB.punkty.ter,
      run: async () => {
        await give('raport');
        await talk(`-: Dwustu dwunastu osób nikt nie zapytał o zgodę. Autor raportu chciał z tym iść do prokuratora.
-: Podpisano: T. Wolski. Od rana ciągle trafiam na to nazwisko.`);
      },
    },
    {
      id: 'reg',
      l: 'Regał z kartami wyjazdów',
      ...UKLAD_LAB.punkty.reg,
      run: async () => {
        await give('zgloszenie');
        await talk(`-: Oddychał. Rozmawiał z nimi. Prosił, żeby zapalić światło.
-: Mieli ponad dwadzieścia minut, żeby wezwać karetkę. Zamiast tego zrobili mu skan.`);
      },
    },
    {
      id: 'tub',
      l: 'Pusta tuba',
      ...UKLAD_LAB.punkty.tub,
      run: async () => {
        await give('echo');
        await talk(`-: W dwóch tubach ktoś jest. Trzecia stoi pusta, a podłoga obok jest jeszcze mokra.
-: ${has('kapelusz') ? 'Przeczytałem tabliczkę dwa razy. To samo nazwisko było w kapeluszu u Nadii.' : 'Na tabliczce jest nazwisko: Tomasz Wolski. Muszę sprawdzić, gdzie jeszcze się pojawia.'}`);
      },
    },
    {
      id: 'fot',
      l: 'Fotel skanujący',
      ...UKLAD_LAB.punkty.fot,
      run: async () => {
        await talk(`-: Podłokietniki są wytarte do gołej skóry. Ludzie musieli się ich mocno trzymać.
-: ${knows('ja') ? 'Pamiętam ten sufit. To pierwsza rzecz, jaką w życiu zobaczyłem.' : 'Spojrzałem w sufit i miałem wrażenie, że już go kiedyś widziałem.'}`);
      },
    },
    {
      id: 'jub',
      l: 'Zdjęcie z jubileuszu',
      ...UKLAD_LAB.punkty.jub,
      run: async () => {
        await give('fotografia');
        await talk(`-: Osiemnasty stycznia, tort i szampan. Kilka godzin wcześniej zginął człowiek, ale przyjęcia nie odwołali.`);
      },
    },
    {
      id: 'biu',
      l: 'Biurko dyrektora',
      ...UKLAD_LAB.punkty.biu,
      run: async () => {
        if (!G.f.wera1 && !G.f.halski) {
          await talk(`-: Pierwsza szuflada jest pusta. Druga się zacina, a nie chcę zostawić śladów.
-: Ktoś, kto tu bywa, pewnie wie, jak ją otworzyć.`);
          return;
        }
        await give('udzialy');
        await talk(
          G.f.halski
            ? `H: Proszę, niech pan czyta. To wszystko jest zgodne z prawem.
-: Połowa firmy, trzy dni po pogrzebie sprawy. W polu „powód” ktoś wpisał jedno słowo: podziękowanie.`
            : `-: Pociągnąłem mocno, tak jak mówiła. Na wierzchu leżał akt własności.
-: Połowa firmy, trzy dni po tamtej nocy. W polu „powód” ktoś wpisał jedno słowo: podziękowanie.`,
        );
      },
    },
    {
      id: 'ser',
      l: 'Szafy z danymi',
      ...UKLAD_LAB.punkty.ser,
      run: async () => {
        await talk(`-: Każda lampka to jedna zapisana osoba. Są ich tu setki.`);
      },
    },
    { id: 'wyj', l: 'Wyjdź na ulicę', ...UKLAD_LAB.punkty.wyj, to: 'ulica' },
  ],
};
