# Siódmy stopień

Izometryczna gra detektywistyczna noir po polsku, zrobiona w Godocie 4.7. Czołówka, 10 miejsc, 8 postaci, 30 dowodów, 21 wniosków, 10 zakończeń i komplet polskich głosów. Każda część gry leży w osobnym folderze, więc żeby poprawić jedną, wystarczy otworzyć tylko ją.

## Jak uruchomić projekt

1. Pobierz Godot 4.7 lub nowszy (zwykłą wersję, bez .NET) z [godotengine.org](https://godotengine.org/download).
2. W Godocie wybierz „Importuj” i wskaż plik `project.godot`. Pierwsze otwarcie trwa chwilę, bo Godot przygotowuje grafikę.
3. Naciśnij F5 (na Macu Cmd+B).

Gotowy program na Maca, Windows i Linuksa robi się w menu Projekt > Eksport. Ustawienia już tam są, Godot poprosi tylko o pobranie szablonów. Program na Maca nie ma płatnego podpisu Apple, więc przy pierwszym uruchomieniu trzeba go dopuścić w Ustawieniach systemowych, w dziale Prywatność i ochrona.

## Co gdzie leży

| Chcę zmienić | Otwórz |
| --- | --- |
| **Fabuła** | `fabula/` (opis zapisu: `fabula/CZYTAJ.md`) |
| rozmowę z postacią | `fabula/rozmowy/<postać>.txt`, przebieg w pliku `.gd` obok |
| to, co detektyw mówi o przedmiotach w danym miejscu | `fabula/miejsca/<miejsce>.txt`, przebieg w pliku `.gd` obok |
| nazwy i opisy dowodów, wnioski na tablicy | `fabula/dowody.gd`, `fabula/wnioski.gd` |
| podpowiedź „co teraz” i notatki o sprawie | `fabula/dziennik.gd` |
| teksty i ujęcia czołówki | `fabula/czolowka.gd` |
| odtworzenie nocy na schodach | `fabula/final.gd`, `fabula/final.txt` |
| **Postacie** | `postacie/` |
| opisy w aktach, imiona | `postacie/osoby.gd` |
| portret, kolory, model | `postacie/<postać>/` |
| **Zakończenia i ścieżki** | `zakonczenia/` |
| teksty zakończeń | `zakonczenia/opisy.gd` |
| wybory, które do nich prowadzą | `zakonczenia/sciezki.gd` |
| mapę wszystkich ścieżek, bez kodu | `zakonczenia/SCIEZKI.md` |
| **Grafika** | `grafika/` |
| zbliżenia dowodów, kadry czołówki | `grafika/dowody/`, `grafika/film/` |
| światło, cienie, ziarno, efekty | `grafika/shadery/` |
| **Scenografia** | `scenografia/<miejsce>/` |
| wygląd wnętrza | `tlo.webp`, a w świetle latarki `kolor.webp` i `normalne.webp` |
| jak mocno świecą neony na ekranie HDR | `energia.webp` (im jaśniej, tym mocniej) |
| światła, drzwi, kropki, miejsca postaci | scena `<miejsce>.tscn`, węzły `Swiatla`, `Wejscia`, `Punkty`, `Osoby` |
| **Dźwięk** | `dzwiek/muzyka/`, `dzwiek/odglosy/`, `dzwiek/glosy/` |
| **Silnik** | `silnik/` |
| chodzenie, kamerę, latarkę | `gra.gd` (stałe są na samej górze) |
| rozmowy, tablicę, akta, mapę | `interfejs.gd` |
| stawianie stóp na schodach | `biegi.gd`, `stopy.gd` |
| HDR, rozdzielczość, jakość | `obraz.gd` |
| **Pozostałe** | |
| starszą wersję na stronę internetową | `przegladarka/` (ma własny `README.md`) |
| skrypty i pełne rendery, z których powstała grafika i głosy | `warsztat/` (opis: `warsztat/README.md`) |

Do gry w Godocie te dwa ostatnie foldery nie są potrzebne. Godot je pomija.

Miejsca: `biuro`, `ulica`, `bar`, `schody`, `m14` (mieszkanie Nadii), `lab` (archiwum Pamięci), `komisariat`, `sadowa` (mieszkanie Wolskiego), `willa` (dom Halskich), `cmentarz`.
Postacie: `tomasz`, `nadia`, `marek`, `lena`, `bruno`, `halski`, `wera`, `kania`.

## Obraz: 2K, HDR i 30 klatek na sekundę

- Tła mają ok. 3000 pikseli szerokości, a napisy i postacie rysują się zawsze w rozdzielczości ekranu, więc gra jest ostra w 2560 × 1440.
- HDR włącza się sam, kiedy ma go ekran i system. Neony i lampy świecą wtedy jaśniej od bieli. Na zwykłym ekranie obraz wygląda tak jak dotąd.
- Jakość dobiera się sama tak, żeby gra nie schodziła poniżej 30 klatek na sekundę. Najpierw upraszczają się cienie, potem obraz 3D liczy się w mniejszej rozdzielczości i jest wyostrzany.
- W menu, w „Obraz i płynność”, jest test płynności. Przechodzi przez pięć miejsc, pokazuje średnią i najniższą liczbę klatek i wybiera najlepszą jakość dla komputera.

## Jak dodać miejsce do obejrzenia

1. Otwórz wnętrze, na przykład `scenografia/bar/bar.tscn`, i w węźle `Punkty` zduplikuj dowolny punkt.
2. Zmień jego nazwę na przykład na `lustro`, ustaw położenie i podpis.
3. W `fabula/miejsca/bar.gd` dopisz funkcję. Nazwa to zawsze `punkt_` i nazwa punktu:

```gdscript
func punkt_lustro() -> void:
	await rozmowa("bar.lustro")
```

4. W `fabula/miejsca/bar.txt` dopisz:

```
[lustro]
-: Lustro za barem było pęknięte. Nikt go nie wymieniał.
```

Nowa kwestia nie ma nagrania. Przy włączonym lektorze gra spróbuje wtedy użyć głosu systemowego.

## Sprawdzenie

W poleceniach `godot` to program Godot w wersji 4.7.

```
testy/wszystkie_zakonczenia.sh                                                       # przechodzi grę do każdego z 10 zakończeń
godot --headless --path . testy/uruchom.tscn -- testy/teksty.gd                      # kwestie bez nagrania
godot --headless --path . testy/uruchom.tscn --fixed-fps 60 -- testy/schody.gd --test  # stopy na schodach
```

## Sterowanie

Mysz: idź, obejrzyj, porozmawiaj. Przeciągnięcie przesuwa widok, kółko przybliża. F latarka, G głosy, C czyta miejsce i cel, 1 do 9 wybór odpowiedzi, Spacja dalej.

## Licencje

- Postacie i ruch: Microsoft Rocketbox Avatar Library, licencja MIT (`postacie/LICENCJA-Microsoft-Rocketbox.md`).
- Zdjęcia z ludźmi: osoby wymyślone, obrazy zrobione w modelu Z-Image-Turbo (Tongyi-MAI, Apache 2.0) na podstawie własnych renderów.
- Samochód na ulicy: „1957 Buick Roadmaster”, autor: everhard (Sketchfab), licencja CC BY 4.0, przemalowany i ze zmienionymi światłami. Ten podpis musi zostać.
- Czcionki: Bodoni Moda, Literata i Courier Prime, licencja OFL (`grafika/czcionki/`).
- Głosy: wygenerowane komputerowo modelem Chatterbox Multilingual firmy Resemble AI, licencja MIT. Wzorce barwy głosu: Supertonic 3 firmy Supertone, licencja OpenRAIL-M. Warto zostawić w grze informację, że to głosy syntetyczne.
- Silnik: Godot, licencja MIT.
