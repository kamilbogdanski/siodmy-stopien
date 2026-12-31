async function lenaBar() {
  G.f.lenaBar = 1;
  await talk(`T: Wolne?
L: Nie.
-: Miała turkusowe włosy i herbatę, której nawet nie ruszyła. Przyglądała się mojemu kapeluszowi.
L: Zawsze pan tak stoi? Z ręką w kieszeni?
T: Chyba tak. A co?
L: Nic. Ktoś, kogo znałam, też tak stał. Niech pan pogada z Brunem. Będzie mówił, że nic nie wie, ale to nieprawda.`);
}
async function lenaTalk() {
  if (!G.f.lena0) {
    G.f.lena0 = 1;
    G.f.lenaBar = 1;
    await talk(`-: To była ta dziewczyna z baru. Stała przy moim biurku i trzymała rękę na oparciu fotela.
L: Szybko panu poszło. Jemu też zawsze szło szybko.
T: To pani nagrała się na sekretarkę.
L: Tak. Zmieniłam głos, żeby pan nie pytał. Ten człowiek ze schodów to był mój tata.
T: Nazwisko w aktach jest zamalowane.
L: Ja je zamalowałam. Bałam się, że jak pan je zobaczy, to się pan wycofa.`);
    const c = await choose([
      ['„Dlaczego miałbym się wycofać?”', 'a'],
      ['„Pani mnie okłamuje.”', 'b'],
      ['„Przykro mi z powodu pani taty.”', 'c'],
    ]);
    if (c == 'c') G.f.lenaPlus = 1;
    await talk(
      {
        a: `L: Niech pan pojedzie do archiwum, jest otwarte do rana. Ja tego nie umiem powiedzieć na głos.`,
        b: `L: Nie kłamię. Po prostu nie mówię panu wszystkiego. On też tak miał.`,
        c: `-: Przez chwilę wyglądała, jakby miała się rozpłakać.
L: Dziękuję. Nawet pan nie wie, jak dziwnie to słyszeć akurat od pana.`,
      }[c],
    );
    await give('karta');
    await talk(`L: Karta działa tylko w nocy. Potrzebne będą karta wyjazdu z siedemnastego i raport. I niech pan obejrzy trzecią tubę.
L: Tylko niech się pan na mnie za nią nie złości.`);
    return;
  }
  if (knows('ja') && !G.f.lena2) {
    G.f.lena2 = 1;
    await talk(`T: Widziałem trzecią tubę, Leno.
L: Wiem.
L: Zrobili mu skan na schodach i schowali do archiwum. Leżał tam siedem lat. Są w nim jego ostatnie minuty, ale nikt nie umiał ich odczytać. Tylko on sam by umiał.
T: Więc go obudziłaś, wynajęłaś mu biuro i kazałaś szukać mordercy.
L: Pana obudziłam. Myślałam, że to będzie jak odtworzenie nagrania. A potem wszedł pan do baru i zamówił herbatę z dwiema kostkami.`);
    const c = await choose([
      ['„Nie jestem twoim tatą.”', 'n'],
      ['„Pamiętam twój rower. Czerwony, bez dzwonka.”', 'r'],
      ['Nic nie mów', 'm'],
    ]);
    G.f.lena = c;
    await talk(
      {
        n: `L: Wiem. Ale tylko pan pamięta, co on wtedy czuł.`,
        r: `-: Zaśmiała się i zaraz zakryła usta ręką.
L: Sam ten dzwonek odkręcił. Mówił, że jak trzeba, to mam krzyczeć.`,
        m: `-: Staliśmy tak chwilę i żadne z nas nic nie mówiło.`,
      }[c],
    );
    return;
  }
  if (G.f.wera1 && !G.f.lenaW) {
    G.f.lenaW = 1;
    await talk(`L: Widziałam pana z Werą Halską.
T: Zna ją pani?
L: Tylko perfumy. Tata czasem nimi pachniał, jak wracał późno. Mówił, że to z windy.`);
    return;
  }
  await talk(
    has('tasma') && !G.f.tape
      ? `L: Kaseta? Bruno miał ją przez cały ten czas? Magnetofon jest u Morawskiej.`
      : G.f.wyzn
        ? `L: Pójdę na te schody z panem. Siedem lat je omijałam.`
        : `L: Halski zawsze ma przygotowaną jakąś umowę. Niech pan uważa, co podpisuje.`,
  );
}
