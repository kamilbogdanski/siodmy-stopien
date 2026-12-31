// wybory po odtworzeniu nocy: każde ending('nazwa') to zakończenie z opisy.js
// jw: gracz poznał Werę, dz: wie, że światło zgasiła kobieta
async function oskarzenie(jw, dz) {
  await talk(`H: Ciekawa historia. I kto w nią uwierzy?
L: Niech pan powie, kto to zrobił. Na głos.`);
  const w = await choose(
    [
      ['Halski go zepchnął', 'h'],
      ['Nadia Morawska jest winna', 'n'],
      ['Zrobił to Marek, bo echo się zacięło', 'm'],
      jw && ['Zrobiła to Wera Halska', 'f'],
      ['To był wypadek', 'w'],
    ],
    '-',
    'Wszyscy patrzyli na mnie i czekali.',
  );
  if (w == 'n') return ending('kobieta');
  if (w == 'm') return ending('maszyna');
  if (w == 'f') return ending('zona');
  if (w == 'w')
    return ending(
      G.f.oferta &&
        (await choose(
          [
            ['Podpisuję i biorę jego nazwisko', 'u'],
            ['Podpisuję i odchodzę', 'o'],
          ],
          'H',
          'Rozsądnie. Dokumenty na nazwisko Wolski mam w samochodzie. Bierze je pan?',
        )) == 'u'
        ? 'umowa'
        : 'wypadek',
    );
  await talk(`T: Janusz Halski.
H: W sądzie zapytają pana o trzy rzeczy: dlaczego, jak i gdzie jest dowód. Proszę, słucham.`);
  let ok = 0;
  for (const [q, a, g, b] of [
    [
      'Dlaczego miałbym to zrobić?',
      ['raport', 'tasma'],
      `T: Przez ten raport. Dwieście dwanaście kopii bez zgody. Rano miał trafić do prokuratora.
-: Lena spojrzała na Halskiego. On patrzył w podłogę.`,
      `H: To niczego nie wyjaśnia.`,
    ],
    [
      'Jak niby miałem tu wejść przed wypadkiem?',
      ['domofon'],
      `T: Własną kartą, o 23.31. Dziewięć minut później zgasło światło.
H: Karty się pożycza, już panu mówiłem.`,
      `H: Byłem wtedy w domu. Nic, co pan pokazał, temu nie przeczy.`,
    ],
    [
      'Co mnie łączy z tym miejscem?',
      ['spinka', 'fotografia'],
      `T: Spinka, która leżała pod siódmym stopniem. I zdjęcie z następnego ranka, na którym już jej pan nie ma.
-: Odruchowo zakrył ręką mankiet.`,
      `H: Bardzo ładne. Tylko co to ma wspólnego ze mną?`,
    ],
  ]) {
    await say('H', q);
    const c = await pickClue(q);
    if (c && a.includes(c)) {
      ok++;
      snd.hitc();
      await talk(g);
    } else {
      snd.bad();
      await talk('H: ' + b.slice(3));
    }
  }
  if (ok < 3) return ending('nazwisko');
  if (dz && jw) {
    const v = await choose(
      [
        ['Powiedz, że światło zgasiła Wera', 'w'],
        ['Przemilcz to', 'm'],
      ],
      'W',
      'I to już wszyscy, prawda?',
    );
    if (v == 'w') {
      G.f.weraWin = 1;
      await talk(`T: Nie wszyscy. Światła nie zgasił pani mąż. Zgasiła je pani.
-: Zdjęła rękawiczki, powoli, palec po palcu, i podała mi je jak komuś w szatni.
W: Mówiłam ci, Janusz, że on jest dobry. Tego pierwszego też nie doceniłeś.`);
    } else
      await talk(`-: Nic nie powiedziałem. Wera ledwo widocznie skinęła mi głową.
-: Nie wiedziałem, które z nas ma teraz dług u drugiego.`);
  }
  await talk(`N: Ja to potwierdzę. Był tam. Zapytał mnie, ile chcę za milczenie.
M: To te same buty. Poznaję kroki.`);
  if (G.f.kaniaSw)
    await talk(`-: Na dole trzasnęła brama. Po schodach wszedł sierżant Kania, w mundurze.
P: Pan dyrektor zadzwonił do mnie tamtej nocy i kazał wpisać awarię światła. Powtórzę to w sądzie.
P: Wtedy nie przyjechałem. To przynajmniej teraz.`);
  await talk(`-: Halski usiadł na schodach, akurat na siódmym stopniu. Skrzypnęło.
H: Jeśli pan z tym pójdzie do sądu, wyłączą wszystkie echa. Dwieście dwanaście osób w jedną noc. I pana też.
L: Zrobię tak, jak pan zdecyduje. Pan, nie mój tata.`);
  // komplet to dowody i wnioski podstawowe, bez dodatkowych
  const all = Object.keys(CL).every((k) => DODATKOWE.has(k) || has(k)) && DED.every((d) => d.extra || knows(d.id));
  const z = await choose(
    [
      ['Oddaję wszystko prokuratorowi', 'p'],
      has('tasma') && ['Oddaję kasetę tylko Lenie', 'l'],
      ['Przyjmuję ofertę Halskiego', 'u'],
      G.f.weraWyzn && !G.f.weraWin && ['Przyjmuję propozycję Wery', 'd'],
      all && ['Zeznawać w sądzie jako ECHO-4', 'c', 'am'],
    ],
    '-',
    all
      ? 'Mam wszystkie dowody. I jest jeszcze coś, o czym Halski nie pomyślał: pamiętam tamtą noc. Mogę być świadkiem.'
      : 'Mam jego twarz i jego wspomnienia. Ale tę decyzję podejmę sam.',
  );
  return ending({ p: 'wolski', l: 'lena', u: 'umowa', c: 'swiadek', d: 'wera' }[z]);
}
