# Zdjęcia z ludźmi

Ludzie na zdjęciach mają wyglądać jak prawdziwi. Dlatego render z Blendera (`blender/zdjecia.py`, `blender/widoki.py`) jest tylko szkicem ustawienia postaci, a zdjęcie powstaje z niego w modelu Z-Image-Turbo (Tongyi-MAI, licencja Apache 2.0, działa na procesorze). Osoby są wymyślone.

1. Model: `HF_HUB_DISABLE_XET=1 hf download Tongyi-MAI/Z-Image-Turbo --local-dir zit`, potem `bf.py` (zapis w połowie precyzji, mieści się w 15 GB pamięci).
2. Opisy są w `opisy.json`. Po zmianie: `tekst.py`.
3. `obraz.py nazwa:siła:ziarno:kroki`, np. `uscisk:0.85:1:9`. Szkic w `we/`, wynik w `wy/`. Siła 0,8 zmienia ludzi całkowicie, 0,6 trzyma się szkicu.
4. Wynik trafia do `/tmp/mh/foto/`, dalej `blender/foto_post.py` (odbitka czarno-biała) i `blender/obrazki.py` (ramka na ścianie).

Ten sam opis człowieka powtarzaj we wszystkich zdjęciach tej osoby, wtedy pozostaje podobny do siebie.
