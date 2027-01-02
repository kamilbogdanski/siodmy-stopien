# Kadry czołówki

1. `kadry.py` przygotowuje szkice z dawnych kadrów i opisy, `../fotorealizm/obraz.py k_NAZWA:0.6:1:8` robi z nich realistyczne kadry.
2. `kadry_popraw.py` i `kreda.py` poprawiają napisy, plakaty i obrys, `kadry_wstaw.py` zapisuje kadry z mapami głębi do obu wersji gry.
3. Ruch liczy gra: kamera jedzie w głąb kadru, postacie oddychają, leci dym, w tubach bąbelki, w świetle pył. Ustawienia dla każdego kadru: tabela `ZYCIE` w `silnik/czolowka.gd` i `przegladarka/grafika/czolowka-obraz.js`, rysowanie w `grafika/shadery/film.gdshader`.
4. `reklama.py`, `reklama2.py` i `tablice.py` robią plakaty z prawdziwymi twarzami i zdjęcia na tablicach śledczych (biuro i Sadowa mają różne).

Próba zamiany kadrów na wideo (FastWan2.2 5B) się nie udała: detektyw gubił kapelusz i płaszcz, a na budce pojawiała się trzecia ręka.
