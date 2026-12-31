const LOG = [
  [() => 1, 'Mam sprawdzić sprawę 114. Siedem lat temu ktoś zginął na schodach przy Nadbrzeżnej 7.'],
  [() => knows('prad'), 'W aktach jest nieprawda. Tamtej nocy na klatce był prąd.'],
  [() => G.f.kod, 'Bruno podał mi kod do bramy: 1701. To data tamtej nocy.'],
  [() => G.f.wera0, 'Przyszła do mnie kobieta imieniem Wera. Dawała pieniądze, żebym zostawił tę sprawę.'],
  [() => has('kroki'), 'Marek słyszał, jak dwie osoby wchodzą na górę, a schodzi tylko jedna.'],
  [() => G.f.lena0, 'Lena jest córką ofiary. Dała mi kartę do archiwum Pamięci.'],
  [() => knows('ja'), 'Ofiara to Tomasz Wolski. Ja jestem jego echem.'],
  [() => G.f.halski, 'Halski proponuje mi dokumenty Wolskiego, jeśli podpiszę, że to był wypadek.'],
  [() => G.f.weraWyzn, 'Wera przyznała, że to ona zgasiła światło. Proponuje mi układ.'],
  [() => G.f.wyzn, 'Nadia opowiedziała mi, co widziała.'],
  [() => G.f.kania, 'Sierżant Kania wpisał awarię do akt, bo podyktował mu ją Halski.'],
  [() => has('bilety'), 'Wolski miał bilety nad morze na następny ranek. Trzy.'],
  [() => G.f.lenaS, 'Lena przychodzi do mieszkania ojca na Sadowej. Niczego tam nie rusza.'],
  [() => has('prawa', 'rekawiczka'), 'Druga rękawiczka do pary leżała w szufladzie Wery.'],
  [() => G.f.grob, 'Byłem na grobie Wolskiego. Ktoś przynosi mu kwiaty.'],
];
const goal = () =>
  !has('akta', 'foto')
    ? 'Przejrzyj akta i zdjęcie na biurku'
    : !knows('prad')
      ? 'Otwórz tablicę i połącz akta ze zdjęciem'
      : !has('automat') && !G.f.kod
        ? 'Rozejrzyj się po ulicy Nadbrzeżnej'
        : !G.f.kod
          ? 'Porozmawiaj z Brunem w barze'
          : !G.f.nadia0
            ? 'Wejdź do bramy, kod 1701. Czwarte piętro, lokal 14'
            : !has('kroki')
              ? 'Porozmawiaj z Nadią i Markiem. Sprawdź klatkę z latarką'
              : !G.f.lena0
                ? 'Wróć do biura, ktoś tam czeka'
                : !has('echo', 'zgloszenie', 'raport')
                  ? 'Przeszukaj archiwum Pamięci'
                  : !knows('ja')
                    ? has('kapelusz')
                      ? 'Sprawdź na tablicy, kto zginął na schodach'
                      : 'Obejrzyj kapelusz na wieszaku u Nadii'
                    : !G.f.halski
                      ? 'Wróć do Pamięci i porozmawiaj z Halskim'
                      : !G.f.wyzn
                        ? 'Porozmawiaj jeszcze raz z Nadią'
                        : !has('tasma')
                          ? 'Zajrzyj do Bruna albo idź od razu na schody'
                          : G.f.wera1 && !G.f.weraWyzn && has('udzialy', 'liscik')
                            ? 'Zapytaj Werę, gdzie była tamtej nocy'
                            : 'Idź na schody i odtwórz tamtą noc';
const lamp = () => G.f.latarka || ((G.f.latarka = 1), toast('Masz latarkę. Włącz ją i podejdź bliżej, a zobaczysz ukryte ślady'));
