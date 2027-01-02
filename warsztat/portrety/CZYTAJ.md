# Żywe portrety w rozmowach

Każdy portret to jedno realistyczne zdjęcie wymyślonej osoby i arkusz jej min. Gra składa z tego ruch na bieżąco.

1. `szkice.py` robi szkic ze starego portretu i opis, a `../fotorealizm/obraz.py p_NAZWA:0.66:1:8` zamienia go w zdjęcie (Z-Image-Turbo, Apache 2.0).
2. `wym.py NAZWA lewe_oko_x y prawe_oko_x y usta_x y [jasność]` zapisuje w `twarze.json`, gdzie jest twarz.
3. `tlo.py NAZWA` wycina tło (BiRefNet, MIT) i liczy głębię (Depth Anything V2 Small, Apache 2.0).
4. `zywa.py NAZWA` robi arkusz: 7 ułożeń ust i 6 ułożeń oczu (LivePortrait, MIT, wagi z `KlingTeam/LivePortrait`).
Gotowe zdjęcia są w `../rendery/portrety/*_foto.png`.

5. `wstaw.py FOLDER` wkłada wynik do obu wersji gry: `portret.webp`, `mimika.webp`, `glebia.webp` i wymiary w `postacie/mimika.txt` (Godot) oraz `przegladarka/postacie/mimika.json`.

Arkusz `mimika.webp` ma 4 kolumny i 4 rzędy. Dwa górne rzędy to usta: zamknięte, uchylone, otwarte, szeroko, „e/i”, „o/u”, „s/f”. Dwa dolne to oczy: otwarte, przymknięte, zamknięte, w prawo, w lewo, uniesione brwi.

Ruch ust do nagrań jest w `dzwiek/glosy/usta.txt` i `przegladarka/dzwiek/glosy/usta.json`: 20 cyfr na sekundę, każda to numer ułożenia. Po zmianie nagrań uruchom `python3 warsztat/glosy/usta.py`.

Mruganie, spojrzenia, oddech i ruch głowy: `silnik/portret.gd` i `przegladarka/silnik/portret.js` (te same reguły).
