# Warsztat

Rzeczy, z których powstała gra. Do uruchomienia gry nie są potrzebne. Plik `.gdignore` sprawia, że Godot pomija ten folder.

- `do-gry.py`: zamienia obraz na rozmiar i format gry i wkłada go na miejsce, w Godocie i w `przegladarka/`. Wnętrza podmienia tylko w `przegladarka/`.
- `glosy/`: `zbierz.py` wyszukuje teksty do nagrania, `lektor.py` nagrywa brakujące (opis: `glosy/STYL.md`), `nagraj.py` to obróbka i starszy sposób nagrywania, `klucz.py` liczy nazwy plików. Pracują na tekstach z `przegladarka/`. Teksty i nazwy nagrań w Godocie są takie same, więc nowe mp3 trzeba skopiować także do `dzwiek/glosy/`.
- `godot/`: skrypty, którymi dane gry (wnętrza, postacie, dźwięki, teksty) zostały przeniesione do Godota.
- `rendery/`: pełne rendery PNG z Blendera (wnętrza, dowody, kadry, portrety) i tekstury postaci.
- `fotorealizm/`: zamienia szkice z Blendera w zdjęcia z prawdziwie wyglądającymi ludźmi (opis: `fotorealizm/CZYTAJ.md`). `blender/chwyt.py` układa dłoń detektywa na latarce.
- `blender/`: skrypty Pythona do Blendera (moduł `bpy`).

## Skrypty przenoszące do Godota

| Plik | Co robi |
| --- | --- |
| `iso.py` | nowsza wersja `blender/iso.py`: zapisuje też prawdziwą jasność świateł (HDR) i kierunki powierzchni |
| `glb.py`, `glb2.py` | modele postaci i dane wnętrz |
| `lit.py`, `buduj.gd`, `bud.sh`, `pokoje.json` | sceny wnętrz i postaci w Godocie |
| `teksty.py`, `dane.py` | teksty i dane fabuły |
| `wnetrze_wstaw.py`, `wnetrze_zasoby.gd` | wstawiają nowy render dowolnego wnętrza (np. `r_m14.py 1.4 34`) do obu wersji: obrazy, bryłę i siatkę chodzenia, bez ruszania reszty sceny |
| `obrazy_wstaw.py` | podmienia same obrazy wnętrza po nowym renderze, np. `obrazy_wstaw.py bar`; bryła i światła zostają |
| `dzw.cjs`, `dzw.html` | muzyka i odgłosy zapisane do plików |

Mają wpisane ścieżki robocze, tak jak skrypty Blendera. Uruchomione ponownie nadpiszą ręczne poprawki w Godocie.

## Skrypty Blendera

| Plik | Co robi |
| --- | --- |
| `r_biuro.py`, `r_ulica.py`, `r_bar.py`, `r_schody.py`, `r_m14.py`, `r_lab.py`, `r_komisariat.py`, `r_sadowa.py`, `r_willa.py`, `r_cmentarz.py` | wnętrza: render, kolory bez światła, bryła, siatka chodzenia i światła |
| `iso.py`, `lib.py` | wspólne: meble, materiały, kamera, zapis |
| `rek.py`, `rekwizyty.json` | realistyczne meble i przedmioty ze Sketchfaba (lista autorów w pliku), dywany (`dywan()`), rura Marka (`karbowany()`) |
| `r_clue.py`, `r_clue3.py`, `clue_w.py`, `fot2.py`, `tex3.cjs` | zbliżenia dowodów |
| `zdjecia.py`, `foto_post.py` | zdjęcia z ludźmi (Nadia i Marek, ślub Halskich, uścisk dłoni, telewizja) i ich obróbka |
| `widoki.py` | widoki z okien i witryna baru |
| `obrazki.py` | ramki ze zdjęciami, rysunki, portret, sejf, plakaty, telewizor, telefon (napisy robi `napisy-widoki.cjs`) |
| `auto.py` | samochód na ulicy: wczytuje model z Objaverse (CC BY 4.0, autorzy w pliku) i przemalowuje; wybór zmienną `AUTKO` (`buick` albo `airflow`) |
| `obrys.py` | obrys kredą |
| `film.py`, `twarz.py` | dawne kadry czołówki, teraz szkice dla `../czolowka/` |
| `cast2.py`, `rb.py`, `rbt.py`, `wera_tex.py` | obsada i tekstury |
| `chexp3.py` | eksport modeli i ruchów do gry |
| `por2.py` | dawne portrety, teraz szkice dla `../portrety/` |
| `logo.py` | logo |
| `siatki.py`, `siatki_test.py`, `siatki_obraz.py` | sama siatka chodzenia, bez renderu, i jej sprawdzenie |

Pozostałe pliki to starsze wersje i pomocnicze kawałki, z których korzystają powyższe.

Uwaga: skrypty są przeniesione bez zmian i mają wpisane ścieżki robocze `/tmp/mh` i `/tmp/bl`. Potrzebują też modeli Microsoft Rocketbox i czcionek, których tu nie ma. Przed renderowaniem trzeba je przygotować. Wersje programów i sposób uruchomienia są w `blender/WERSJE.txt`.

W `rendery/` brakuje tylko pełnego portretu Wery. Jest w rozmiarze z gry.

`blender/tekstury/` to gotowe tekstury napisów i papierów (skrypty szukają ich w `/tmp/bl/tex`). `rendery/tekstury-postaci/kania-zrodlo/` to retuszowane tekstury sierżanta Kani w pełnym rozmiarze (w Rocketbox: Security_Male_01).
