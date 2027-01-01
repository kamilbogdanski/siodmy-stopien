const MIEJSCE_BAR = {
  n: 'Bar „Pod Zerem”',
  open: () => knows('prad'),
  start: UKLAD_BAR.start,
  from: UKLAD_BAR.from,
  hint: () => (knows('ja') && !has('tasma') ? 'Bruno coś dla ciebie ma' : has('kroki') && !G.f.wera1 ? 'Wera siedzi w rogu' : ''),
  npcs: () => [
    { id: 'bruno', ...UKLAD_BAR.postacie.bruno, l: 'Bruno', run: brunoTalk },
    ...(!has('kroki')
      ? [{ id: 'lena', ...UKLAD_BAR.postacie.lena, l: 'Dziewczyna w rogu', run: lenaBar }]
      : [{ id: 'wera', ...UKLAD_BAR.postacie.wera, l: 'Wera', run: weraBar }]),
  ],
  hots: [
    {
      id: 'sza',
      l: 'Szafa grająca',
      ...UKLAD_BAR.punkty.sza,
      run: async () => {
        await talk(`-: Jest w niej jedna płyta, i to porysowana. Trąbka przeskakuje zawsze w tym samym miejscu.`);
      },
    },
    {
      id: 'men',
      l: 'Napis kredą',
      ...UKLAD_BAR.punkty.men,
      run: async () => {
        await talk(`-: „Na kreskę nie dajemy”. A pod spodem, prawie starte: „oprócz Tomka”.
-: ${knows('ja') ? 'Czyli to o mnie. O nim. Sam już nie wiem.' : 'Tomek. Tak jak ja.'}`);
      },
    },
    {
      id: 'pla1',
      l: 'Plakat turnieju',
      ...UKLAD_BAR.punkty.pla1,
      run: async () => {
        await widok('plakat', 'Plakat turnieju');
        await talk(`-: Turniej rzutek, dziś noc czterdziesta siódma. Chyba nikt nie zapisał, kiedy miał się skończyć.`);
      },
    },
    {
      id: 'sto',
      l: 'Stolik pod oknem',
      ...UKLAD_BAR.punkty.sto,
      hid: 1,
      run: async () => {
        await talk(`-: Ktoś wydrapał coś pod blatem: „T.W. czeka 22.50”.
-: Chciał, żeby zostało po nim choć tyle, na wypadek gdyby ktoś go szukał.`);
        G.f.stolik = 1;
        if (!has('liscik')) {
          await give('liscik');
          await talk(`-: W szparze pod blatem tkwiła jeszcze złożona karteczka. Papier dawno zżółkł, ale szminka dalej jest czerwona.
-: Czyli to on czekał, a ona miała przyjść.`);
        }
      },
    },
    { id: 'wyj', l: 'Wyjdź na ulicę', ...UKLAD_BAR.punkty.wyj, to: 'ulica' },
  ],
};
