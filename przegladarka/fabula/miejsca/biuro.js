const MIEJSCE_BIURO = {
  n: 'Biuro detektywa',
  open: () => 1,
  start: UKLAD_BIURO.start,
  from: UKLAD_BIURO.from,
  hint: () => (!G.f.lena0 && has('kroki') ? 'Ktoś tu na ciebie czeka' : ''),
  enter: async () => {
    if (!G.f.intro) {
      G.f.intro = 1;
      snd.ring();
      await talk(`-: Padało od trzech dni. Siedziałem w biurze i czekałem, aż ktoś zadzwoni z jakąkolwiek sprawą.
-: Kiedy w końcu zadzwonił, nie zdążyłem odebrać. Nagrał się na sekretarkę.`);
    }
  },
  npcs: () =>
    G.f.weraTu
      ? [{ id: 'wera', ...UKLAD_BIURO.postacie.wera, l: 'Wera', run: () => {} }]
      : has('kroki') && !(G.f.lena0 && !G.f.halski)
        ? [{ id: 'lena', ...UKLAD_BIURO.postacie.lena, l: 'Lena', run: lenaTalk }]
        : [],
  hots: [
    {
      id: 'sek',
      l: 'Sekretarka',
      ...UKLAD_BIURO.punkty.sek,
      run: async () => {
        await give('sekretarka');
        if (!G.f.sek) {
          G.f.sek = 1;
          await talk(`K: Chodzi o sprawę sto czternaście. Nadbrzeżna 7, schody między czwartym a piątym piętrem. Napisali, że spadł.
K: Akta leżą w kopercie pod pana drzwiami. Zapłaciłem z góry. Proszę sprawdzić, czy na pewno spadł.
K: I niech pan uważa na siódmy stopień. Skrzypi.
-: Głos był zniekształcony, nie wiem nawet, czy to mężczyzna. Ale skoro wie, który stopień skrzypi, to musiał po tych schodach chodzić.`);
        }
      },
    },
    {
      id: 'akta',
      l: 'Teczka z aktami',
      ...UKLAD_BIURO.punkty.akta,
      run: async () => {
        await give('akta');
        await talk(`-: „Upadek w wyniku awarii oświetlenia”. Pięć zdań i sprawa zamknięta.
-: Nazwisko ofiary ktoś zamalował tuszem. Klient nic o tym nie wspomniał.`);
      },
    },
    {
      id: 'foto',
      l: 'Zdjęcie ze schodów',
      ...UKLAD_BIURO.punkty.foto,
      run: async () => {
        await give('foto');
        await talk(`-: Schody, obrys kredą, noc. Zwykłe zdjęcie z miejsca wypadku.
-: Tylko w rogu coś się świeci. Muszę to porównać z aktami.`);
      },
    },
    {
      id: 'szu',
      l: 'Szuflada biurka',
      ...UKLAD_BIURO.punkty.szu,
      run: async () => {
        await give('szuflada');
        await talk(`-: Szukałem ołówka, a znalazłem rachunek za czynsz.
-: Według niego wynajmuję to biuro od dwudziestu jeden dni. A byłem pewien, że siedzę tu od lat.`);
      },
    },
    {
      id: 'tab',
      l: 'Tablica śledcza',
      ...UKLAD_BIURO.punkty.tab,
      run: async () => {
        await talk(`-: Tu przypinam wszystko, co znajdę. Czasem dopiero jak dwie rzeczy wiszą obok siebie, widać, że coś nie gra.`);
        setTimeout(() => $('#bB').click(), 50);
      },
    },
    {
      id: 'okno',
      l: 'Okno',
      ...UKLAD_BIURO.punkty.okno,
      run: async () => {
        await widok('okno_biuro', 'Widok z okna');
        await talk(`-: Leje. O tej porze po ulicy chodzą już tylko ci, co muszą.
-: Naprzeciwko wisi reklama firmy Pamięć: „Nikt nie musi odchodzić na dobre”. Podobno mają kolejkę na pół roku.`);
      },
    },
    {
      id: 'kan',
      l: 'Kanapa',
      ...UKLAD_BIURO.punkty.kan,
      run: async () => {
        await talk(`-: Tu sypiam. Koc jest złożony, a poduszka gładka, jakby nikt jej nie dotykał.
-: ${knows('ja') ? 'Teraz wiem, dlaczego. Echa nie śpią. Ja tylko myślałem, że śpię.' : 'Dziwne, nie pamiętam, żebym ją poprawiał.'}`);
      },
    },
    {
      id: 'tv',
      l: 'Telewizor',
      ...UKLAD_BIURO.punkty.tv,
      run: async () => {
        await widok('telewizor', 'Wiadomości');
        await talk(
          `-: W wiadomościach dyrektor Halski z Pamięci otwierał kolejny oddział. Uśmiechał się i poprawiał spinki przy mankietach.`,
        );
      },
    },
    {
      id: 'wyj',
      l: 'Wyjdź na ulicę',
      ...UKLAD_BIURO.punkty.wyj,
      if: () => knows('prad'),
      run: async () => {
        if (!G.f.wera0 && !has('kroki')) await weraBiuro();
        setTimeout(() => go('ulica'), 30);
      },
    },
  ],
};
