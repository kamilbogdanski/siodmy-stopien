# Fabuła

- `miejsca/<miejsce>.txt` i `rozmowy/<osoba>.txt` to same teksty. Można je poprawiać w zwykłym edytorze.
- Pliki `.gd` o tej samej nazwie mówią, co po czym następuje: jaki dowód dostaje gracz, jakie ma odpowiedzi, co zapamiętuje gra.
- `dowody.gd`, `wnioski.gd`, `dziennik.gd`, `final.gd`, `czolowka.gd`: dowody, tablica, cel i dziennik, ostatnia scena, film otwierający.
- Zakończenia są osobno w `zakonczenia/`, a podpisy i opisy ludzi w `postacie/osoby.gd`.

## Zapis w plikach .txt

    [klucz]                 zaczyna fragment, w grze woła się go jako „plik.klucz”
    B: Dobry wieczór.       jedna kwestia: litera mówiącego, dwukropek, tekst

Litery: T Tomasz, N Nadia, M Marek, L Lena, B Bruno, H Halski, W Wera, P sierżant Kania, K głos w słuchawce, G nagranie Wolskiego, - myśli detektywa.

Tekst zależny od stanu śledztwa: `{wiem:ja|tekst A|tekst B}` pokazuje A, jeśli gracz ma wniosek „ja”, a inaczej B.
Tak samo działają `mam:` (dowód), `brak:` (nie ma dowodu) i `fakt:` (znacznik fabuły). Warunki łączy się przecinkiem.

## Po zmianie tekstu

Nagranie lektora jest przypisane do dokładnej treści kwestii. Po poprawce trzeba je nagrać od nowa, inaczej gra przeczyta ją głosem systemowym.
Listę brakujących i zbędnych nagrań wypisuje `godot --headless --path . testy/uruchom.tscn -- testy/teksty.gd`.
