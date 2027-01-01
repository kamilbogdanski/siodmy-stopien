// kania: przyznał się przy ladzie; kaniaC: rozmowa na cmentarzu już była
const kaniaNaCmentarzu = () => G.f.kania && knows('ja') && !G.f.kaniaC;
const MIEJSCE_KOMISARIAT = {
  n: 'Komisariat, nocna zmiana',
  open: () => has('bezpiecznik'),
  start: UKLAD_KOMISARIAT.start,
  hint: () => (!has('dyzur') ? 'Ktoś wpisał do akt awarię' : G.f.kania && !has('klucze') ? 'Depozyt jest otwarty' : ''),
  enter: async () => {
    if (!G.f.kom) {
      G.f.kom = 1;
      await talk(`-: Na komisariacie był tylko dyżurny. Pachniało starą kawą i mokrymi płaszczami.`);
    }
  },
  npcs: () => (kaniaNaCmentarzu() ? [] : [{ id: 'kania', ...UKLAD_KOMISARIAT.postacie.kania, l: 'Sierżant Kania', run: kaniaTalk }]),
  hots: [
    {
      id: 'kk_dyz',
      l: 'Książka dyżurów',
      ...UKLAD_KOMISARIAT.punkty.kk_dyz,
      run: async () => {
        if (!has('dyzur'))
          await talk(`-: Na ladzie leżała dzisiejsza książka dyżurów, a pod ladą stały starsze.
-: Dyżurny poszedł nastawić wodę na herbatę, więc wyjąłem tę sprzed siedmiu lat.`);
        await give('dyzur');
        await talk(`-: Wpisali awarię światła, zanim ktokolwiek tam pojechał.
-: Czyli skąd o niej wiedzieli? Od Halskiego, przez telefon.`);
      },
    },
    {
      id: 'kk_dep',
      l: 'Szafy z depozytem',
      ...UKLAD_KOMISARIAT.punkty.kk_dep,
      run: async () => {
        if (!G.f.kania) {
          await talk(`P: Do depozytu tylko dyżurny.
-: Nawet nie podniósł głowy. Na jednej z szuflad widziałem numer 114.`);
          return;
        }
        if (!has('klucze'))
          await talk(`-: W szufladzie 114 leżała tylko jedna koperta. Przez siedem lat nikt po nią nie przyszedł.`);
        await give('klucze');
        await talk(`-: Sadowa 12, mieszkanie 3. Mogę tam pojechać.
-: ${knows('ja') ? 'Znam ten adres. To znaczy on go znał. Mieszkał tam z Leną.' : 'Ten adres z czymś mi się kojarzył, tylko nie wiedziałem z czym.'}`);
      },
    },
    {
      id: 'kk_tel',
      l: 'Telefon dyżurnego',
      ...UKLAD_KOMISARIAT.punkty.kk_tel,
      run: async () => {
        await talk(
          has('dyzur')
            ? `-: Na ten telefon zadzwonił wtedy Halski.
-: Dyżurny odebrał, zapisał i nikogo o nic nie zapytał.`
            : `-: Stary telefon z pękniętą słuchawką. Przez cały czas, kiedy tu stałem, ani razu nie zadzwonił.`,
        );
      },
    },
    {
      id: 'kk_lis',
      l: 'Listy gończe',
      ...UKLAD_KOMISARIAT.punkty.kk_lis,
      run: async () => {
        await talk(`-: Dwa listy gończe. Za Kulawego Edka dają trzysta, za Cichego tylko pięćdziesiąt.
-: Obok wisi stara klepsydra. Chyba nikt nie pamięta, żeby ją zdjąć.`);
      },
    },
    {
      id: 'kk_zeg',
      l: 'Zegar',
      ...UKLAD_KOMISARIAT.punkty.kk_zeg,
      run: async () => {
        await talk(`-: Zegar stoi. Pokazuje za dwadzieścia pięć pierwsza.
P: Zepsuł się dawno temu. Miałem go oddać do naprawy.
-: ${has('dyzur') ? 'O tej godzinie zadzwonił Halski. Może to przypadek, ale dyżurny szybko zmienił temat.' : 'Nie zapytałem, jak dawno.'}`);
      },
    },
    {
      id: 'kk_zdj',
      l: 'Zdjęcie w ramce',
      ...UKLAD_KOMISARIAT.punkty.kk_zdj,
      run: async () => {
        await widok('zdj_uscisk', 'Zdjęcie w ramce');
        await talk(`-: Dyrektor Halski i komendant podają sobie ręce. Pod spodem podpis, że Pamięć kupiła komisariatowi nowe radiowozy.
-: ${G.f.lena0 ? 'Lena mówiła, że on ma tu znajomych. Miała rację.' : 'Hojny człowiek.'}`);
      },
    },
    {
      id: 'kk_cel',
      l: 'Pusta cela',
      ...UKLAD_KOMISARIAT.punkty.kk_cel,
      run: async () => {
        const c = await choose(
          [
            ['Zajrzyj do środka', 'd'],
            ['Odejdź', 'o'],
          ],
          '-',
          'Cela jest pusta, a drzwi są otwarte. Dziś nikogo nie zamknęli.',
        );
        if (c == 'd')
          await talk(`-: Na ścianie ktoś wydrapał kreski, po jednej za każdy dzień.
-: ${has('porecz') ? 'Przypomniały mi się rysy na poręczy przy Nadbrzeżnej.' : 'Naliczyłem jedenaście.'}`);
      },
    },
    {
      id: 'kk_law',
      l: 'Ławka dla petentów',
      ...UKLAD_KOMISARIAT.punkty.kk_law,
      run: async () => {
        await talk(`-: Na tej ławce się czeka, kiedy ktoś nie wrócił do domu.
-: ${G.f.lena0 ? 'Ciekawe, czy Lena też tu wtedy siedziała. Miała czternaście lat.' : 'Teraz nie czeka nikt.'}`);
      },
    },
    { id: 'kk_wyj', l: 'Wyjdź na ulicę', ...UKLAD_KOMISARIAT.punkty.kk_wyj, to: 'ulica' },
  ],
};
