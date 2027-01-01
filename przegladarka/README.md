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
- Informacje z `silnik/licencje.html` trafiają do złożonej gry i mają w niej zostać.
