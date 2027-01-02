"""Wstawia portrety do obu wersji gry: python3 wstaw.py FOLDER_Z_WYNIKAMI (pliki NAZWA_portret.png, _mimika.png, _glebia.png i NAZWA.json z zywa.py)."""
import json, os, sys
from PIL import Image

Z = sys.argv[1].rstrip('/') + '/'
K = os.path.abspath(__file__).rsplit('/warsztat/', 1)[0] + '/'
p = K + 'przegladarka/postacie/mimika.json'
M = json.load(open(p)) if os.path.exists(p) else {}
for n in ['tomasz', 'lena', 'nadia', 'bruno', 'halski', 'marek', 'wera', 'kania']:
    if not os.path.exists(Z + n + '.json'):
        print('brak', n)
        continue
    M[n] = json.load(open(Z + n + '.json'))
    for w in ('', 'przegladarka/'):
        g = K + w + f'postacie/{n}/'
        q = 92 if w == '' else 84
        Image.open(Z + n + '_portret.png').save(g + 'portret.webp', quality=q, method=6)
        Image.open(Z + n + '_mimika.png').convert('RGB').save(g + 'mimika.webp', quality=q - 2, method=6)
        Image.open(Z + n + '_glebia.png').convert('L').convert('RGB').save(g + 'glebia.webp', quality=80, method=6)
t = json.dumps(M, separators=(',', ':'), ensure_ascii=False)
open(p, 'w').write(t)
open(K + 'postacie/mimika.txt', 'w').write(t)
