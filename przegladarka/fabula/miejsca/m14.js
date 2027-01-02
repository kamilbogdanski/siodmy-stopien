const MIEJSCE_M14 = {
  n: 'Lokal 14',
  open: () => G.f.nadia0,
  start: UKLAD_M14.start,
  hint: () => (knows('cena') && !G.f.wyzn ? 'Porozmawiaj jeszcze raz z Nadią' : ''),
  enter: async () => {
    if (!G.f.nadia0) {
      G.f.nadia0 = 1;
      await talk(`-: Otworzyła, zanim zdążyłem zapukać. Spojrzała na mnie i wypuściła z rąk filiżankę.
N: Boże.
N: Przepraszam. To przez to światło na klatce. Wzięłam pana za kogoś innego.
T: Za kogo?
N: Nieważne. Niech pan wejdzie, bo ciągnie ze schodów.`);
    }
  },
  npcs: () => [
    { id: 'nadia', ...UKLAD_M14.postacie.nadia, l: 'Nadia', run: nadiaTalk },
    { id: 'marek', ...UKLAD_M14.postacie.marek, look: false, l: 'Marek', run: marekTalk },
  ],
  hots: [
    {
      id: 'kap',
      l: 'Kapelusz na wieszaku',
      ...UKLAD_M14.punkty.kap,
      run: async () => {
        await give('kapelusz');
        if (!G.f.kap) {
          G.f.kap = 1;
          await talk(`-: Męski, filcowy, bardzo zadbany. Nie należy do Marka, on nosi czapkę.
-: Przymierzyłem go, sam nie wiem dlaczego. Pasował idealnie.
N: Proszę to zdjąć. Słyszy pan? Proszę to zaraz zdjąć.`);
        }
      },
    },
    {
      id: 'fot',
      l: 'Zdjęcia na ścianie',
      ...UKLAD_M14.punkty.fot,
      run: async () => {
        await widok('zdj_nadia', 'Zdjęcia na ścianie');
        await talk(
          `-: Nadia i Marek nad jeziorem. Potem Nadia sama. Na nowszych zdjęciach znów są razem, tylko że ona się starzeje, a on nie.`,
        );
      },
    },
    {
      id: 'mag',
      l: 'Magnetofon',
      ...UKLAD_M14.punkty.mag,
      run: async () => {
        if (has('tasma')) await playTape();
        else await talk(`-: Stary magnetofon. Kasety w środku nie ma, ale kurzu też nie. Ktoś o niego dba.`);
      },
    },
    {
      id: 'kre',
      l: 'Za kredensem',
      ...UKLAD_M14.punkty.kre,
      hid: 1,
      run: async () => {
        if (!G.f.nadiaPek) {
          await talk(`-: Za kredensem jest wsunięta teczka. Chciałem ją wyjąć, ale Nadia patrzyła mi na ręce.
-: Najpierw muszę z nią porozmawiać.`);
          G.f.s_kre = 0;
          return;
        }
        await give('umowa');
        await talk(`-: Podpisana o 00.40. Dziewięć minut po jego śmierci.
-: Człowiek ledwo umarł, a Halski już miał gotową umowę.`);
      },
    },
    {
      id: 'okn',
      l: 'Okno',
      ...UKLAD_M14.punkty.okn,
      run: async () => {
        await widok('okno_nadia', 'Widok z okna');
        await talk(`-: Niżej świeci różowy neon baru, a na ulicy widać mój samochód. Nadia nie zasłania okna. Mówi, że woli widzieć, kto idzie.`);
      },
    },
    { id: 'wyj', l: 'Wyjdź na klatkę', ...UKLAD_M14.punkty.wyj, to: 'schody' },
  ],
};
