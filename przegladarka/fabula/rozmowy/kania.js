// Sierżant Kania, dyżurny z nocy 17 stycznia. kaA, kaB, kaC: trzy kłamstwa, wystarczy złapać go na dwóch
async function kaniaTalk() {
  if (!G.f.kania0) {
    G.f.kania0 = 1;
    await talk(`P: Dobry wieczór. W czym mogę pomóc?
-: Podniósł głowę i upuścił długopis.
P: Przepraszam. Kogoś mi pan przypomina.
T: Chodzi mi o sprawę sto czternaście. Wypadek na Nadbrzeżnej.
P: To było siedem lat temu. Ta sprawa jest zamknięta.
T: Wiem. Mam tylko parę pytań.`);
  }
  if (G.f.kania) {
    if (has('czek') && !G.f.kaniaCz) {
      G.f.kaniaCz = 1;
      await talk(`T: Znalazłem książeczkę czekową Halskiego. Dostał pan od niego pięć tysięcy.
-: Zdjął czapkę i położył ją na ladzie.
P: Żona wtedy chorowała, a dach nam przeciekał. Wziąłem te pieniądze.
P: Dach naprawiłem. Ale do dziś mi wstyd.`);
      return;
    }
    await talk(
      has('klucze')
        ? G.f.kaniaC
          ? `P: Pamiętam o wszystkim. Jak będę potrzebny, niech pan zadzwoni.`
          : `P: Klucze pan ma, więcej nic tu nie zostało. Ja siedzę do szóstej, jakby co.`
        : `P: Szuflada sto czternaście, w szafie z depozytem. Niech pan weźmie, co tam jest.`,
    );
    return;
  }
  const r = await interro(
    'kania',
    'P',
    [
      {
        t: 'W protokole jest awaria światła, to była awaria. To stary dom, tam ciągle coś się psuje.',
        p: `T: Ktoś to sprawdził?
P: No, chyba elektryk. Nie pamiętam, to było dawno.`,
        e: {
          bezpiecznik: async () => {
            G.f.kaA = 1;
            await talk(`T: Byłem tam. Bezpieczniki są całe. Ktoś po prostu opuścił dźwignię.
P: Może dozorca?
T: Prawie o północy? I tylko na dwóch piętrach?
-: Nie odpowiedział. Zaczął układać papiery, które już były ułożone.`);
          },
          foto: async () => {
            G.f.kaA = 1;
            await talk(`T: To zdjęcie z waszych akt. Niech pan spojrzy w róg.
P: To jest przycisk windy.
T: Świeci się. Czyli prąd był.
P: Rzeczywiście. Nikt mi nigdy tego nie pokazał.`);
          },
        },
      },
      {
        t: 'Pojechaliśmy od razu, jak tylko przyszło zgłoszenie.',
        p: `T: Od razu to znaczy kiedy?
P: No, od razu. Może po kilku minutach, bo padało.`,
        e: {
          dyzur: async () => {
            G.f.kaB = 1;
            await talk(`T: To pan pisał? Telefon za dwadzieścia pięć pierwsza, a radiowóz dopiero po pierwszej.
-: Przeczytał to dwa razy.
P: Ja pisałem. Powiedział mi, że nie ma się co spieszyć.`);
          },
          zgloszenie: async () => {
            G.f.kaB = 1;
            await talk(`T: Dziewięć minut po północy ten człowiek jeszcze żył i mówił.
P: Jak to żył? Mnie powiedzieli, że zginął na miejscu.
P: Gdybym wiedział, sam wezwałbym karetkę.`);
          },
        },
      },
      {
        t: 'Kim był ten człowiek, tego już nie pamiętam. Mamy dużo takich spraw.',
        p: `T: Nazwisko w aktach jest zamalowane. Nie zdziwiło to pana?
P: Pierwsze słyszę.
-: Mówił do mnie, ale ani razu nie spojrzał mi w twarz.`,
        e: {
          kapelusz: async () => {
            G.f.kaC = 1;
            await talk(`-: Położyłem na ladzie kapelusz z karteczką w środku.
P: Skąd pan to ma?
P: Dobrze. Wolski, Tomasz Wolski. Pamiętam, sam wpisywałem to nazwisko.`);
          },
        },
      },
      {
        t: 'Żyję z pensji. Od nikogo nie wziąłem ani grosza.',
        if: () => has('czek'),
        p: `T: Od nikogo? Na pewno?
P: Przecież mówię.`,
        e: {
          czek: async () => {
            G.f.kaA = G.f.kaB = G.f.kaniaCz = 1;
            await talk(`T: To książeczka czekowa Halskiego. Dzień po wypadku dostał pan pięć tysięcy.
P: Żona wtedy chorowała, a dach nam przeciekał. Wziąłem te pieniądze.
P: Dach naprawiłem. Ale do dziś mi wstyd.`);
          },
        },
      },
    ],
    () => [G.f.kaA, G.f.kaB, G.f.kaC].filter(Boolean).length >= 2,
  );
  if (r != 'ok') {
    if (r == 'out')
      await talk(`P: Proszę już iść. Mam raport do napisania.
-: Muszę wrócić z czymś konkretnym, wtedy będzie musiał mi odpowiedzieć.`);
    return;
  }
  await talk(`-: Długo milczał.
P: Zadzwonił Halski. Sam, osobiście. Powiedział, że był wypadek, awaria światła, i żebym tak wpisał.
P: No to wpisałem. To był dyrektor Pamięci, a ja jestem zwykłym dyżurnym.
T: I nie zapytał pan o nic?
P: Nie. Dopiero jak odłożyłem słuchawkę, pomyślałem, że powinienem.`);
  const c = await choose([
    ['„Mógł pan pojechać.”', 'm'],
    ['„Dlaczego mi pan to mówi?”', 'd'],
    ['Podnieś mu długopis', 'p'],
  ]);
  G.f.kaniaO = c;
  await talk(
    {
      m: `P: Mogłem. To są trzy przecznice stąd. Myślę o tym, kiedy tamtędy idę.`,
      d: `P: Bo pan pierwszy zapytał. Za rok idę na emeryturę i nie chcę tego ze sobą zabierać.`,
      p: `P: Dziękuję. Myślałem, że będzie pan na mnie krzyczał.`,
    }[c],
  );
  await talk(`P: W depozycie zostały jego klucze, szuflada sto czternaście. Dzwoniłem wtedy do rodziny, ale odebrało dziecko i nie wiedziałem, co powiedzieć.
P: Niech pan je weźmie.`);
  G.f.kania = 1;
}
async function kaniaGrob() {
  G.f.kaniaC = 1;
  await talk(`-: Przy alejce stał sierżant Kania. Był w mundurze i całkiem przemoczony.
P: Czasem tu przychodzę. Ale jeszcze nigdy nie podszedłem do samego grobu.
T: Dlaczego nie?
P: Wstyd mi. Co ja mu powiem?
-: Spojrzał na nazwisko na kamieniu, a potem na mnie.
P: Wtedy przy ladzie od razu pana poznałem, ze zdjęć. Pomyślałem, że zwariowałem. Jest pan jego echem, prawda?
T: Tak, jestem.`);
  const c = await choose(
    [
      ['„Będę potrzebował świadka.”', 's'],
      ['„Chodźmy tam razem.”', 'r'],
      ['Zostaw go samego', 'z'],
    ],
    'P',
    'Mogę coś jeszcze dla pana zrobić?',
  );
  if (c != 'z') G.f.kaniaSw = 1;
  await talk(
    {
      s: `P: Mam powiedzieć, że wziąłem pieniądze?
T: Że Halski kazał panu wpisać awarię.
P: Dobrze. Powiem wszystko, o pieniądzach też. Niech pan tylko da znać, kiedy.`,
      r: `-: Podeszliśmy razem. Zdjął czapkę i przez chwilę stał bez słowa.
P: Przepraszam, panie Wolski. Powinienem był wtedy przyjechać.
P: Jak będzie pan potrzebował świadka, to przyjdę. Powiem, jak było.`,
      z: `T: Nie, dziękuję. Niech pan idzie do domu, bo się pan przeziębi.
P: Zaraz pójdę.
-: Kiedy się obejrzałem, dalej tam stał.`,
    }[c],
  );
}
