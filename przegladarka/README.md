# Siódmy stopień: wersja przeglądarkowa

Starsza wersja gry, na stronę internetową (Three.js). Główna wersja jest w Godocie, w folderze wyżej, i nie bierze danych stąd. Ta wersja bierze z niej tylko ostrzejsze tła. Polecenia poniżej uruchamiaj w folderze `przegladarka/`. Każda część gry leży w osobnym folderze, więc żeby poprawić jedną, wystarczy otworzyć tylko ją.

## Co gdzie leży

| Chcę zmienić | Otwórz |
| --- | --- |
| **Fabuła** | `fabula/` |
| rozmowę z postacią | `fabula/rozmowy/<postać>.js` |
| to, co detektyw mówi o przedmiotach w danym miejscu | `fabula/miejsca/<miejsce>.js` |
| nazwy i opisy dowodów, wnioski na tablicy | `fabula/dowody.js`, `fabula/wnioski.js` |
| podpowiedź „co teraz” i notatki o sprawie | `fabula/dziennik.js` |
| teksty i kolejność ujęć czołówki | `fabula/czolowka.js` |
| odtworzenie nocy na schodach | `fabula/final.js` |
| **Postacie** | `postacie/` |
| opisy w aktach, imiona | `postacie/osoby.js`, `postacie/imiona.js` |
| portret, teksturę, model | `postacie/<postać>/` |
| miny i ruch ust w rozmowie | `postacie/<postać>/mimika.webp`, `silnik/portret.js` (robi je `../warsztat/portrety/`) |
| **Zakończenia i ścieżki** | `zakonczenia/` |
| teksty zakończeń | `zakonczenia/opisy.js` |
| wybory, które do nich prowadzą | `zakonczenia/sciezki.js` |
| mapę wszystkich ścieżek, bez kodu | `zakonczenia/SCIEZKI.md` |
| **Grafika** | `grafika/` |
| zbliżenia dowodów | `grafika/dowody/` |
| kadry czołówki, logo | `grafika/film/`, `grafika/logo.js` |
| wygląd okien, przycisków, kolory, czcionki | `grafika/style/` (kolory są na górze `podstawa.css`) |
| **Scenografia** | `scenografia/<miejsce>/` |
| wygląd wnętrza | `tlo.webp` (`albedo.webp`: to samo bez światła, widać je pod latarką) |
| światła padające na postacie | `swiatla.json`: `[x, y, z, kolor, moc]` |
| gdzie są przedmioty, drzwi i postacie | `uklad.js` |
| **Dźwięk** | `dzwiek/muzyka.js` (muzyka i odgłosy), `dzwiek/glosy/` (nagrania) |
| **Silnik** | `silnik/` |
| chodzenie i omijanie przeszkód | `chodzenie.js` |
| kamerę, latarkę, migotanie świateł | `petla.js` |
| okno rozmowy i przesłuchania | `rozmowa.js` |
| tablicę, akta, mapę | `ekrany.js` |
| rysowanie i ruch postaci | `postac.js` |
| stawianie stóp na schodach | `stopy.js` |

Miejsca: `biuro`, `ulica`, `bar`, `schody`, `m14` (mieszkanie Nadii), `lab` (archiwum Pamięci), `komisariat`, `sadowa` (mieszkanie Wolskiego), `willa` (dom Halskich), `cmentarz`.
Postacie: `tomasz`, `nadia`, `marek`, `lena`, `bruno`, `halski`, `wera`, `kania`.

`../warsztat/` to skrypty i pełne rendery, z których powstała grafika i głosy. Do samej gry nie są potrzebne.

## Jak złożyć grę

Potrzebny jest tylko [Node.js](https://nodejs.org) 18 lub nowszy:

```
node narzedzia/buduj.mjs
```

Powstaje `gotowe/index.html` oraz foldery `gotowe/glosy/` i `gotowe/tla/`. W `tla/` są ostrzejsze tła z Godota (`../scenografia/<miejsce>/tlo.webp` i `kolor.webp`). Pobierają je tylko komputery, po wejściu do danego miejsca, a obraz ma tam do 2560 × 1440. Po zmianie wyglądu wnętrza podmień więc oba tła. Strona z grą leży na gałęzi `gh-pages`. Do grania potrzebny jest internet, bo bibliotekę Three.js strona pobiera z sieci.

## Jak podmienić obraz

Obrazek może mieć format webp, png albo jpg. Zostaw tę samą nazwę i usuń stary plik. Skrypt `../warsztat/do-gry.py` robi to sam i dobiera właściwy rozmiar. Dowody, portrety, kadry i tekstury postaci podmienia od razu także w Godocie:

```
python3 ../warsztat/do-gry.py dowod spinka nowa-spinka.png
```

Jeśli zmieniasz układ wnętrza (ściany, meble), sama podmiana `tlo.webp` nie wystarczy. Kształt pokoju i miejsca, po których można chodzić, są w `bryla.bin` i `siatka.json`, a te powstają razem z renderem w Blenderze.

## Jak zmienić tekst

W rozmowach każda linia zaczyna się od litery postaci: `T` Tomasz, `N` Nadia, `M` Marek, `L` Lena, `B` Bruno, `H` Halski, `W` Wera, `K` głos w słuchawce, `G` nagranie z kasety, `P` sierżant Kania, `-` myśl detektywa.

Zmieniona kwestia traci nagranie głosu. Listę kwestii do nagrania pokaże `python3 ../warsztat/glosy/zbierz.py --sprawdz`. Do czasu nagrania gra użyje polskiego głosu systemowego, jeśli urządzenie go ma.

## Sprawdzenie

```
npm install
npx playwright install chromium
npm test
```

`npm test` składa grę i przechodzi ją od początku do zakończenia „Świadek ECHO-4”. Pozostałe zakończenia: `node testy/przejscie.cjs wolski szybko` (nazwy są w `zakonczenia/SCIEZKI.md`). Lista miejsc po kliknięciu samochodu i obrazy przy oglądaniu: `node testy/samochod.cjs`. Stopy na schodach: `node testy/schody.cjs`, dojście do punktów w nowych miejscach: `node testy/dojscia.mjs .`.

## Licencje

- Postacie i ruch: Microsoft Rocketbox Avatar Library, MIT (`postacie/LICENCJA-Microsoft-Rocketbox.md`).
- Czcionki Bodoni Moda, Literata i Courier Prime: OFL (`grafika/czcionki/`).
- Głosy: wygenerowane komputerowo modelem Chatterbox Multilingual (Resemble AI), MIT. Wzorce barwy głosu: Supertonic 3 (Supertone), OpenRAIL-M.
- Zdjęcia z ludźmi: osoby wymyślone, obrazy zrobione w modelu Z-Image-Turbo (Tongyi-MAI, Apache 2.0) na podstawie własnych renderów.
- Samochód na ulicy: „1957 Buick Roadmaster”, autor: everhard (Sketchfab), licencja CC BY 4.0, przemalowany i ze zmienionymi światłami. Ten podpis musi zostać.
- Meble i przedmioty we wnętrzach, Sketchfab, licencja CC BY 4.0, ze zmienionymi kolorami (te podpisy też muszą zostać):
  - „Old Wooden Grand Piano”, autor: Mikael H., https://sketchfab.com/3d-models/c7c82e2445544191b541f2240ae8c4e7
  - „old_leather_armchair”, autor: VoGAn, https://sketchfab.com/3d-models/ae47fb3d061045569f1089aaabd840ca
  - „Toska Armchair & Sofa”, autor: Nikolay Kudrin, https://sketchfab.com/3d-models/2e62bad1b0f94bdaa84bb09dd26157b5
  - „Old Radiator”, autor: thethieme, https://sketchfab.com/3d-models/8a1a2e0263aa401591c1e87d824a79ef
  - „Old Paper & Cardboard Boxes”, autor: TooManyDemons, https://sketchfab.com/3d-models/72a4804f8a4d4de18e59abb60b81c54f
  - „Dining Chair”, autor: soidev, https://sketchfab.com/3d-models/05e815d0f2f64647b646e9b71f8ec9ed
  - „Simple Soviet Wooden Chair”, autor: Artem P, https://sketchfab.com/3d-models/30861044fa0d4d0b858cdc9eaa843af4
  - „Old Books”, autor: Zian, https://sketchfab.com/3d-models/f92ca232c92648a2aa28fa1ca3f9b907
  - „Bankers Lamp”, autor: Scar56, https://sketchfab.com/3d-models/570e3b45fed34efb8b22ca9b5b7eea39
  - „Wooden Bench”, autor: 3DMish, https://sketchfab.com/3d-models/dd5f87e5b8644111b8180515eed4c54e
  - „Old Fridge”, autor: sergeilihandristov, https://sketchfab.com/3d-models/6b2862c241754f5d81690e8664e41091
  - „Old Bed”, autor: donnichols, https://sketchfab.com/3d-models/210be84bcb5449f5a9f66a923c8ae307
  - „Stereophonic tape recorder "Electronics TA1-003"”, autor: Osho, https://sketchfab.com/3d-models/f6e9ec5953854dff94176c36b877c519
  - „1930s style typewriter - w/o branding”, autor: Kuba Wójcik, https://sketchfab.com/3d-models/1d6009449fe84fd79454c4081eb743bf
  - „Vintage Metal Ashtray”, autor: Mattyew, https://sketchfab.com/3d-models/e3a5fd374386419680a26a3acaa18728
  - „Old Radio asset”, autor: Whostea, https://sketchfab.com/3d-models/1964f665e352451484eab70ecffb87d4
  - „Potted Plant”, autor: laanita, https://sketchfab.com/3d-models/83986836419445edb3e507b9eb0c786b
  - „Kid's bicycle”, autor: Led_Astray, https://sketchfab.com/3d-models/82804c107ec44b0e87ce8d6c465e75d6
  - „Dumpster (Old and weathered)”, autor: thethieme, https://sketchfab.com/3d-models/15e01b41d44f412a842cf393d4eb73ca
  - „Old leather sofa model”, autor: Pixel, https://sketchfab.com/3d-models/7685aa243cf14c3b9c5c443c62fc3bb1
  - „Old Sofa”, autor: glezova, https://sketchfab.com/3d-models/3fe7ed15c42e48b8820792e8cef64f93
  - „Vintage Telephone -  Paramount Classics”, autor: Lobke Van Gheluwe, https://sketchfab.com/3d-models/44a79d5b8dc649189179d3744768c0b8
  - „Old Suitcase // Game Ready”, autor: Xlay3D, https://sketchfab.com/3d-models/1c927d3999e643bcaba078f03b7b2ee7
  - „Retro-style Desk Fan”, autor: futaba@blender, https://sketchfab.com/3d-models/79bb384f2ed545a5ae8c2b9cfa06cd8f
  - „Coat Rack”, autor: Whostea, https://sketchfab.com/3d-models/72e821fc75d9473183a63d548959693b
  - „Trash bags”, autor: Bohdan Lvov, https://sketchfab.com/3d-models/cd134204748b4e28a9e3494638cc595f
  - „1950s Wall Clock”, autor: AleixoAlonso, https://sketchfab.com/3d-models/9bd21849d1d04837b4a317d1d5ac6a9e
- Twarze w rozmowach, zdjęcia i dywany: Z-Image-Turbo (Apache 2.0). Ruch twarzy: LivePortrait (MIT). Głębia: Depth Anything V2 (Apache 2.0). Wszystkie postacie są wymyślone.
- Informacje z `silnik/licencje.html` trafiają do złożonej gry i mają w niej zostać.
