# Siódmy stopień, wersja przeglądarkowa: jak tu pracować

Czytaj tylko folder, którego dotyczy prośba. Tabela „Co gdzie leży” w `README.md` mówi, który to. Do grafiki, scenografii i stylów nie trzeba otwierać `fabula/`, a do tekstów `silnik/`.

- Składanie: `node narzedzia/buduj.mjs` → `gotowe/index.html`. Nie edytuj `gotowe/`.
- Pliki JS są łączone w jeden moduł w kolejności z `narzedzia/kolejnosc.mjs`. Nie ma importów, nazwy są wspólne. Nowy plik dopisz do kolejności.
- `fabula/miejsca/X.js` bierze położenia z `scenografia/X/uklad.js` (`...UKLAD_X.punkty.id`). Tekst zmieniaj w pierwszym, położenie w drugim. Wyjątek: ustawienie postaci w `fabula/final.js` i wejście Wery w `fabula/rozmowy/wera.js`.
- Dowód to wpis w `fabula/dowody.js` i obraz `grafika/dowody/<id>`. `kreda` jest obrazem bez wpisu.
- `G.f.*` to stan rozmów zapisywany u graczy. Nie zmieniaj nazw pól, identyfikatorów ani klucza `akta-echo4`, bo zepsujesz zapisy.
- Po zmianie tekstu: `python3 ../warsztat/glosy/zbierz.py --sprawdz` wypisze kwestie bez nagrania.
- Testy: `node testy/przejscie.cjs swiadek`, potem dowolne zakończenie z dopiskiem `szybko`. Zmianę wyglądu sprawdź zrzutem z samej gry.
- Teksty po polsku, mają brzmieć po ludzku. Styl: noir lat 50., bez neonów w interfejsie.
- Główna wersja jest w Godocie, w folderze wyżej, i nie bierze danych stąd. Zmiana tekstu lub fabuły tutaj wymaga tej samej zmiany tam.
