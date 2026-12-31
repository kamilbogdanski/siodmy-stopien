async function halskiScene() {
  G.f.halski = 1;
  refresh();
  const h = npcs.find((n) => n.id == 'halski').f;
  focus = h.o.position;
  await talk(`-: W gabinecie za szybą zapaliło się światło. Mężczyzna w muszce nalewał sobie whisky. Mnie nie zaproponował.
H: Numer cztery. No proszę. Poprzednie trzy nie dotarły nawet do drzwi.
T: Jakie poprzednie?
H: Panna Wolska próbowała już wcześniej. Uparta jest, po ojcu.`);
  await halskiTalk(1);
}
async function halskiTalk(first) {
  if (!first && G.f.halDone) {
    await talk(`H: Moja propozycja jest aktualna. Ale nie będę czekał w nieskończoność.`);
    return;
  }
  const r = await interro(
    'halski',
    'H',
    [
      {
        t: 'Przyjechałem na Nadbrzeżną dopiero po zgłoszeniu. Chwilę po północy, razem z ekipą.',
        p: `T: Pamięta pan, czy padało?
H: Pamiętam, że wszyscy byliśmy wstrząśnięci. Tak też jest w oświadczeniu dla prasy.`,
        e: {
          dyzur: async () => {
            G.f.halA = 1;
            await talk(`T: To książka dyżurów z komisariatu. Sam pan zadzwonił i kazał wpisać awarię światła.
H: Zgłosiłem wypadek. Każdy by zgłosił.
T: Tylko że na policję pan zadzwonił, a po karetkę nie.`);
          },
          czek: async () => {
            G.f.halA = 1;
            await talk(`T: Dzień po wypadku dał pan pięć tysięcy sierżantowi, który miał wtedy dyżur.
H: Często pomagamy policji.
T: Czekiem na nazwisko? Za drobne naprawy?
-: Nic na to nie powiedział.`);
          },
          domofon: async () => {
            G.f.halA = 1;
            await talk(`T: Karta numer 01, godzina 23.31. Prawie czterdzieści minut wcześniej, niż pan mówi.
H: Karty się czasem pożycza.
T: Kartę dyrektora?
H: Niech pan spróbuje to udowodnić w sądzie. Echo w sądzie, chętnie zobaczę.`);
          },
        },
      },
      {
        t: 'Pan Wolski zmarł na miejscu. Nie dało się nic zrobić.',
        p: `T: Kto to stwierdził?
H: Moi specjaliści.`,
        e: {
          zgloszenie: async () => {
            G.f.halB = 1;
            await talk(`T: „Oddycha, przytomny, prosi o światło”. A pod decyzją o skanie jest pana podpis.
-: Nie dopił. Odstawił szklankę na biurko.
H: Uratowałem z niego tyle, ile się dało. Gdyby nie ja, nie byłoby pana na świecie. Mógłby pan podziękować.`);
          },
        },
      },
      {
        t: 'Lubiłem go. Rzetelny pracownik. O nic się nie spieraliśmy.',
        p: `T: Rzetelny człowiek mógł pana dużo kosztować.
H: Mógł. Ale nie kosztował.`,
        e: {
          raport: async () => {
            G.f.halC = 1;
            await talk(`T: Dwieście dwanaście ech bez zgody. Tego wieczoru miał panu oddać ten raport.
H: Chciał wyłączyć dwieście dwanaście osób. Czyichś mężów, matki, dzieci. Pan też by był na tej liście, wie pan? Niech się pan zastanowi, po czyjej jest stronie.`);
          },
        },
      },
      {
        t: 'Moja żona nic o tym nie wie. Proszę jej w to nie mieszać.',
        if: () => has('udzialy'),
        p: `T: Sama się w to wmieszała. Była u mnie w biurze.
H: Wera chodzi, gdzie chce. Dawno przestałem pytać.`,
        e: {
          udzialy: async () => {
            G.f.halC = 1;
            await talk(`T: Trzy dni po śmierci Wolskiego oddał jej pan połowę firmy. Za co jej pan dziękował?
-: Zerknął na drzwi, jakby mogła za nimi stać.
H: Kiedyś zrozumie pan, że z niektórymi kobietami lepiej być w spółce niż w sporze.`);
          },
        },
      },
      {
        t: 'Spinki do mankietów? Mam kilkanaście par. Dlaczego pan pyta?',
        if: () => has('spinka'),
        p: `T: Tak z ciekawości. Patrzę na pana mankiety.
H: Zawodowy nawyk, rozumiem.`,
        e: {
          spinka: async () => {
            G.f.halA = 1;
            await talk(`-: Położyłem spinkę na biurku, znakiem do góry. Patrzył na nią dłużej, niż powinien.
H: Musiała mi się odpiąć, kiedy przy nim klęczałem.
T: Leżała pod siódmym stopniem. A on leżał na półpiętrze.`);
          },
        },
      },
    ],
    () => [G.f.halA, G.f.halB, G.f.halC].filter(Boolean).length >= 2,
  );
  G.f.halDone = 1;
  await talk(
    r == 'ok'
      ? `-: Przestał się uśmiechać.
H: No dobrze. Ile pan chce?`
      : `H: Zmęczył mnie pan. Pomówmy konkretnie. Ile pan chce?`,
  );
  await talk(`H: Podpisze pan, że to był wypadek. A ja dam panu jego dokumenty, mieszkanie i emeryturę. Będzie pan Tomaszem Wolskim, oficjalnie i do końca życia.
H: A jak ten raport wyjdzie na jaw, sąd każe wyłączyć wszystkie echa. Marka spod czternastki. I pana też.
T: Muszę się zastanowić.
H: Ma pan czas do rana.`);
  G.f.oferta = 1;
}
