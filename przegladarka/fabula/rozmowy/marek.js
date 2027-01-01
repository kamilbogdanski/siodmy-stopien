async function marekTalk() {
  if (!G.f.marek0) {
    G.f.marek0 = 1;
    await talk(`-: Stał w niebieskim świetle, podpięty kablem do ściany. Uśmiechnął się, ale z małym opóźnieniem.
M: Dobry wieczór. Pan już tu był.
T: Nie, jestem pierwszy raz.
M: Kroki są te same.`);
  }
  if (G.f.wyzn && has('notes') && !G.f.marekNotes) {
    G.f.marekNotes = 1;
    const c = await choose(
      [
        ['„Byłeś na liście Wolskiego. Nikt cię nie zapytał o zgodę.”', 'p'],
        ['„Nie, nic takiego.”', 'n'],
      ],
      'M',
      'Pan coś o mnie wie. Słyszę po głosie.',
    );
    await talk(
      c == 'p'
        ? `M: Domyślałem się. Nie pamiętam, żebym coś podpisywał.
M: Tylko niech pan nie mówi Nadii. Ona myśli, że sam tego chciałem.
T: Dobrze. Nie powiem.`
        : `M: Dobrze. Jak pan nie chce, to nie musi pan mówić.
-: Notes zostawiłem w kieszeni. Może kiedyś mu powiem.`,
    );
    return;
  }
  if (has('kroki')) {
    await talk(
      G.f.wyzn
        ? `M: Kiedy pan to skończy, to mnie wyłączą?
T: Nie wiem.
M: Dobrze, że pan mówi wprost. Nadia mówi, że nie, ale ona się boi.`
        : `M: Dwie osoby w górę, jedna w dół. Dalej już nic nie słyszałem.`,
    );
    return;
  }
  const c = await choose(
    [
      ['„Powiedz mi tylko, jakie kroki słyszałeś.”', 'l'],
      ['„Powiedz, kto zepchnął tego człowieka.”', 'r'],
      ['Nie męcz go teraz', 'x'],
    ],
    'M',
    'O tamtej nocy nie mogę mówić. Próbuję, ale słowa mi się urywają.',
  );
  if (c == 'x') return;
  if (c == 'r') {
    G.f.marekZle = 1;
    dark = 1;
    snd.power();
    await talk(`M: To był... to był... to był...
-: Światło przygasło. Nadia od razu stanęła między nami.
N: Mówiłam, że to zablokowali! Niech go pan pyta, co słyszał, a nie kto to był!`);
    dark = 0;
    await talk(`T: Dobrze. Żadnych nazwisk. Tylko kroki.`);
  }
  await talk(`M: Siódmy stopień skrzypi. Skrzypnął dwa razy, czyli szły dwie osoby. Pierwsza lekko, w nowych butach. Druga ciężko. Tak jak pan.
M: Potem coś zgrzytnęło. Potem głosy. Jeden o coś prosił, drugi mówił o pieniądzach.
M: Potem ktoś spadł. Długo spadał.
M: A potem jedna osoba zeszła na dół. Ta w nowych butach. Nie spieszyła się.
M: I winda jeszcze jechała. O nią nikt nie pytał.`);
  await give('kroki');
  G.f.lenaReady = 1;
  snd.ring();
  await talk(`-: W przedpokoju zadzwonił telefon. Nadia odebrała, chwilę słuchała i podała mi słuchawkę.
N: Do pana. Jakaś dziewczyna.`);
  await widok('telefon', 'Telefon Nadii');
  await talk(`T: Słucham. Kto mówi?
L: Dzwonię z pana biura. Było otwarte, więc weszłam. Ten numer znalazłam w aktach na biurku.
L: Niech pan przyjedzie, czekam tu na pana. I niech pan nie dzwoni na policję, Halski ma tam znajomych.`);
}
