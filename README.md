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
| miny i ruch ust w rozmowie | `postacie/<postać>/mimika.webp`, `silnik/portret.gd` (robi je `warsztat/portrety/`) |
| **Zakończenia i ścieżki** | `zakonczenia/` |
| teksty zakończeń | `zakonczenia/opisy.gd` |
| wybory, które do nich prowadzą | `zakonczenia/sciezki.gd` |
| mapę wszystkich ścieżek, bez kodu | `zakonczenia/SCIEZKI.md` |
| **Grafika** | `grafika/` |
| zbliżenia dowodów, kadry czołówki | `grafika/dowody/`, `grafika/film/` |
| ruchome ujęcia czołówki | `grafika/film/*.ogv` (robi je `warsztat/czolowka/`) |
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
- Czcionki: Bodoni Moda, Literata i Courier Prime, licencja OFL (`grafika/czcionki/`).
- Głosy: wygenerowane komputerowo modelem Chatterbox Multilingual firmy Resemble AI, licencja MIT. Wzorce barwy głosu: Supertonic 3 firmy Supertone, licencja OpenRAIL-M. Warto zostawić w grze informację, że to głosy syntetyczne.
- Silnik: Godot, licencja MIT.
