#!/usr/bin/env python3
"""Zamienia obraz (PNG, JPG) na format i rozmiar używany w grze i kładzie go na miejsce. Wymaga: pip install pillow

  python3 warsztat/do-gry.py dowod   spinka  nowa-spinka.png
  python3 warsztat/do-gry.py portret nadia   portret.png       (z przezroczystym tłem)
  python3 warsztat/do-gry.py pokoj   bar     bar.png           (tło i miniatura na mapę, tylko wersja przeglądarkowa)
  python3 warsztat/do-gry.py albedo  bar     bar_alb.png       (kolory bez światła, dla latarki, tylko wersja przeglądarkowa)
  python3 warsztat/do-gry.py film    budka   ujecie.png        (kadr czołówki; nazwa z _z to mapa głębi)
  python3 warsztat/do-gry.py kolor   nadia   tekstura.png      (tekstura postaci; faktura to mapa normalnych)
"""
import os, sys
from PIL import Image

if len(sys.argv) != 4: sys.exit(__doc__)
rodzaj, nazwa, plik = sys.argv[1:]
GODOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
WEB = os.path.join(GODOT, 'przegladarka')
OBIE, TYLKO_WEB = (GODOT, WEB), (WEB,)  # wnętrza w Godocie mają inne rozmiary i osobne warstwy światła, robi je warsztat/godot/
im = Image.open(plik)

def zapisz(im, gdzie, q, dokad=OBIE):
    for r in dokad: zapisz_w(r, im, gdzie, q)

def zapisz_w(R, im, gdzie, q):
    cel = os.path.join(R, gdzie)
    if not os.path.isdir(os.path.dirname(cel)): sys.exit('Nie ma folderu ' + os.path.dirname(gdzie))
    for r in ('webp', 'png', 'jpg', 'jpeg'):
        if os.path.exists(f'{cel}.{r}'): os.remove(f'{cel}.{r}')
    im.save(cel + '.webp', quality=q, method=5, exact=True)
    print(os.path.relpath(cel, GODOT) + '.webp', im.size, os.path.getsize(cel + '.webp') // 1024, 'KB')

if rodzaj == 'dowod': zapisz(im.convert('RGB').resize((860, 860)), f'grafika/dowody/{nazwa}', 78)
elif rodzaj == 'portret':
    im = im.convert('RGBA'); im.thumbnail((760, 950)); zapisz(im, f'postacie/{nazwa}/portret', 82)
elif rodzaj == 'pokoj':
    # wycinek na mapę: lewy górny róg jako część obrazu
    kadr = dict(komisariat=(.15, .12), sadowa=(.15, .12), willa=(.12, .08), cmentarz=(.3, .05), biuro=(.2, .15), ulica=(.25, 0), schody=(.1, .1), m14=(.15, .1), lab=(.2, .1))
    im = im.convert('RGB'); W, H = im.size; zapisz(im, f'scenografia/{nazwa}/tlo', 84, TYLKO_WEB)
    if nazwa in kadr:
        a, b = kadr[nazwa]; mini = im.crop((int(W * a), int(H * b), int(W * (a + .62)), int(H * b + W * .62 * 9 / 16))).resize((640, 360))
    else: mini = im.resize((1600, int(1600 * H / W)))
    zapisz(mini, f'scenografia/{nazwa}/miniatura', 72, TYLKO_WEB)
elif rodzaj == 'albedo':
    im = im.convert('RGB'); zapisz(im.resize((im.width // 2, im.height // 2)), f'scenografia/{nazwa}/albedo', 62, TYLKO_WEB)
elif rodzaj == 'film':
    if nazwa.endswith('_z'): zapisz(im.convert('L').resize((800, 450)), f'grafika/film/{nazwa}', 70)
    elif nazwa.startswith('t_'): zapisz(im.resize((1360, 765)), f'grafika/film/{nazwa}', 84)
    else: zapisz(im.convert('RGB').resize((1600, 900)), f'grafika/film/{nazwa}', 80)
elif rodzaj == 'kolor':
    if im.mode != 'RGBA' or im.getextrema()[3][0] >= 250: im = im.convert('RGB')
    zapisz(im, f'postacie/{nazwa}/kolor', 82)
elif rodzaj == 'faktura':
    im = im.convert('RGB'); zapisz(im.resize((1536, 1024)), f'postacie/{nazwa}/faktura', 84, (GODOT,)); zapisz(im.resize((768, 512)), f'postacie/{nazwa}/faktura', 84, TYLKO_WEB)
else: sys.exit(__doc__)
