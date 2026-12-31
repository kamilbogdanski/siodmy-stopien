const PEOPLE = [
  {
    id: 'tomasz',
    n: 'Tomasz',
    if: () => 1,
    t: () =>
      knows('ja')
        ? 'To ja. Czwarte echo Tomasza Wolskiego. Mam trzy tygodnie i pamiętam całe jego życie.'
        : 'Prywatny detektyw, czyli ja. Mam biuro, płaszcz i kapelusz. Z ostatniego miesiąca pamiętam dziwnie mało.',
  },
  {
    id: 'bruno',
    n: 'Bruno',
    if: () => G.f.bruno0,
    t: () =>
      has('tasma')
        ? 'Przez siedem lat przechowywał kasetę i nikomu o niej nie powiedział.'
        : 'Barman z „Pod Zerem”. Zachowuje się tak, jakby mnie skądś znał.',
  },
  {
    id: 'nadia',
    n: 'Nadia Morawska',
    if: () => G.f.nadia0,
    t: () =>
      G.f.wyzn
        ? 'Zadzwoniła po pomoc, a przyjechała Pamięć. Za milczenie pozwolili jej zatrzymać Marka.'
        : 'Mieszka w lokalu 14. Na mój widok upuściła filiżankę.',
  },
  {
    id: 'marek',
    n: 'Marek',
    if: () => G.f.marek0,
    t: () => 'Echo męża Nadii. Świetnie pamięta dźwięki. Ktoś zablokował mu część wspomnień z tamtej nocy.',
  },
  {
    id: 'lena',
    n: 'Lena',
    if: () => G.f.lena0 || G.f.lenaBar,
    t: () =>
      G.f.lena0
        ? 'Córka ofiary. Cztery lata temu zatrudniła się w Pamięci, żeby dostać się do archiwum.'
        : 'Dziewczyna z baru, turkusowe włosy. Przyglądała mi się przez cały czas.',
  },
  {
    id: 'wera',
    n: 'Wera',
    if: () => G.f.wera0 || G.f.wera1,
    t: () =>
      G.f.weraWyzn
        ? 'Zgasiła światło, a potem zjechała windą. Chce, żebym o tym zapomniał. I umie prosić.'
        : knows('wera')
          ? 'Żona Halskiego. Umówiła się z Wolskim, a potem wystawiła go swojemu mężowi.'
          : G.f.wera1
            ? 'Żona Halskiego. Kiedyś była blisko z Wolskim. Pomaga mi, a ja nie wiem dlaczego.'
            : 'Czarny kostium, czerwone usta, gruba koperta. Chciała, żebym rzucił tę sprawę.',
  },
  {
    id: 'halski',
    n: 'Janusz Halski',
    if: () => G.f.halski || knows('spotkanie'),
    t: () =>
      G.f.halski
        ? 'Dyrektor Pamięci. Chce, żebym podpisał, że to był wypadek.'
        : 'Dyrektor Pamięci. Według akt przyjechał po wypadku. Według domofonu był tam wcześniej.',
  },
  {
    id: 'kania',
    n: 'Sierżant Kania',
    if: () => G.f.kania0,
    t: () =>
      G.f.kaniaSw
        ? 'Wpisał do akt awarię, której nie było. Zgodził się zeznawać przeciwko Halskiemu.'
        : G.f.kania
          ? 'Miał dyżur tamtej nocy. Wpisał do akt to, co kazał mu Halski.'
          : 'Dyżurny z komisariatu. Kiedy mnie zobaczył, upuścił długopis.',
  },
];
