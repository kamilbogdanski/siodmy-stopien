# Siódmy stopień (Godot 4.7, GDScript, Forward+)

Izometryczna gra detektywistyczna noir po polsku. Nazwy w kodzie, komentarze i teksty są po polsku. Otwieraj tylko folder, którego dotyczy zadanie. Tabela „co gdzie leży” jest w README.md.

## Jak to działa
- Scena główna `silnik/gra.tscn`. Autoloady: `Stan` (zapis, fakty, dowody, wnioski), `Dzwiek`, `Lektor`, `Obraz` (HDR, jakość, licznik klatek).
- `silnik/fabula.gd` ładuje `fabula/miejsca/*.gd` (klasa `Miejsce`) i `fabula/rozmowy/*.gd` (klasa `Scena`). Sceny to funkcje z `await`, pomocnicze funkcje (`rozmowa`, `wybierz`, `daj`, `mam`, `wiem`, `fakt`, `ustal`) są w `silnik/scena.gd`.
- Punkt `x` w miejscu `y` woła `punkt_x()` z `fabula/miejsca/y.gd`. Każde miejsce ma też `otwarte()`, `ludzie()`, `wejscie()`, `wskazowka()`.
- Teksty są tylko w plikach `.txt`. Zmiana tekstu unieważnia nagranie, bo nazwa pliku mp3 to skrót głosu i tekstu (`Lektor.skrot`).
- Wnętrze to wyrenderowane tło plus bryła (`bryla.res`) do głębi, cieni i kolizji. Tło, `kolor`, `energia`, `normalne`, bryła, kolizja i siatka powstają z jednego renderu, więc nie przesuwaj ich osobno. 1 jednostka to 1 metr.
- Shadery 2D włączają `przestrzen.gdshaderinc`: przy HDR Godot liczy 2D liniowo, więc kolory przechodzą przez `na_srgb` i `z_srgb`. Każdy nowy shader 2D musi robić to samo.
- W shaderach nie nazywaj zmiennych lokalnych w `.gdshaderinc` tak jak uniformów w pliku, który go włącza. Godot je myli.
- `silnik/stopy.gd` to SkeletonModifier3D. Pozę po poprawkach widać tylko w sygnale `skeleton_updated`.

- `przegladarka/` (starsza wersja Three.js) i `warsztat/` (skrypty, pełne rendery) są pomijane przez Godota (`.gdignore`). Nie czytaj ich, jeśli zadanie ich nie dotyczy. Wersja w Godocie nie bierze z nich danych.

## Styl
- Dialogi: naturalne, proste zdania, tak jak ludzie mówią, bez puent i ozdobnych porównań, bez myślników. Nie przepisuj ich hurtem.
- Znaczniki miejsc to kropki. Interfejs jest noirowy, nie neonowy.
- Dodatkowe dowody i wnioski (cztery nowsze miejsca) nie mogą być wymagane przez żadne zakończenie.

## Sprawdzanie
- Po dodaniu plików: `godot --headless --path . --import`.
- Cała gra: `testy/wszystkie_zakonczenia.sh`. Jedno zakończenie: `godot --headless --path . testy/uruchom.tscn --fixed-fps 60 -- testy/przejscie.gd swiadek [nowe] [lektor]`.
- Obraz: `testy/galeria.gd` (miejsca) i `testy/ekrany.gd` (menu i okna), z `--hdr2d` ta sama ścieżka co na ekranie HDR. Obie wersje mają wyglądać tak samo.
- Cel: co najmniej 30 kl./s w 2560 × 1440 na MacBooku Air M1. Mierzy to test w menu albo `testy/plynnosc.gd`.
