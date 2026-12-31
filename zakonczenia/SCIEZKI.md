# Ścieżki przez grę

Skrót przebiegu bez zaglądania do kodu. Teksty zakończeń są w `opisy.gd`, wybory prowadzące do nich w `sciezki.gd`.

## Główna droga

1. **Biuro.** Sekretarka, akta i zdjęcie. Połączenie akt ze zdjęciem (wniosek „Prąd był”) otwiera wyjście na ulicę. Przy pierwszym wyjściu przychodzi Wera z kopertą.
2. **Ulica i bar.** Automat, domofon, Bruno. Bruno mięknie po pokazaniu wydruku z automatu i podaje kod 1701.
3. **Klatka i lokal 14.** Ślady pod latarką, rozmowy z Nadią i Markiem. Marek opowiada o krokach.
4. **Biuro.** Czeka Lena, daje kartę do archiwum.
5. **Archiwum Pamięci.** Raport, karta wyjazdu, tabliczka ECHO-4. Kapelusz i tabliczka dają wniosek „To ja jestem ofiarą”.
6. **Po zwrocie.** Halski składa ofertę, Nadia się przyznaje (po wniosku „Za co zapłacili Nadii”), Bruno oddaje kasetę, Wera przestaje udawać.
7. **Finał.** Obrys kredą na klatce, kiedy jest już rozmowa z Halskim i wyznanie Nadii: ułożenie sześciu zdarzeń, odtworzenie nocy, wskazanie winnego.

## Kiedy otwierają się miejsca

| Miejsce | Warunek |
| --- | --- |
| Biuro | zawsze |
| Ulica, bar | wniosek „Prąd był” |
| Klatka schodowa | kod od Bruna |
| Lokal 14 | pierwsza rozmowa z Nadią (na mapie), wcześniej wejście z klatki |
| Archiwum | karta Leny |
| Komisariat (dodatkowe) | dowód „Skrzynka bezpieczników” |
| Sadowa 12 (dodatkowe) | klucze z depozytu na komisariacie |
| Willa Halskich (dodatkowe) | pierwsza rozmowa z Werą |
| Cmentarz (dodatkowe) | wniosek „To ja jestem ofiarą” |

## Dziesięć zakończeń

| Nazwa w kodzie | Tytuł | Jak dojść |
| --- | --- | --- |
| `wypadek` | Wypadek | „To był wypadek”, potem odejście bez nazwiska |
| `umowa` | Nowe życie | „To był wypadek” i nazwisko Wolskiego albo przyjęcie oferty Halskiego na końcu |
| `kobieta` | Nadia | wskazanie Nadii |
| `maszyna` | Usterka | wskazanie Marka |
| `zona` | Szukajcie kobiety | wskazanie Wery (trzeba ją wcześniej poznać) |
| `nazwisko` | Za mało dowodów | wskazanie Halskiego i choć jeden zły dowód z trzech |
| `wolski` | Sprawa Wolskiego | Halski, trzy trafne dowody, wszystko dla prokuratora |
| `lena` | Halo, Lena? | jak wyżej, ale kaseta tylko dla Leny (trzeba mieć kasetę) |
| `wera` | Kobieta w czerni | jak wyżej, propozycja Wery (musiała się przyznać i nie została wydana) |
| `swiadek` | Świadek ECHO-4 | jak wyżej, z kompletem 22 dowodów i 14 wniosków podstawowych (osiem dowodów i siedem wniosków z nowych miejsc nie jest wymaganych) |

Trafne dowody przeciwko Halskiemu: raport albo kaseta (motyw), domofon (wejście), spinka albo zdjęcie z jubileuszu (związek z miejscem).

## Wnioski na tablicy

| Wniosek | Dowody |
| --- | --- |
| Prąd był | Akta sprawy 114 + Zdjęcie z klatki |
| Światło ktoś zgasił | Akta sprawy 114 + Skrzynka bezpieczników |
| Byli umówieni | Wydruk z automatu + Rejestr domofonu |
| Ktoś go zepchnął | Kroki, które słyszał Marek + Rysy na poręczy |
| Czekał na kobietę | Zeszyt Bruna + Liścik spod blatu |
| Światło zgasiła kobieta | Skrzynka bezpieczników + Damska rękawiczka |
| W. to Wera Halska | Liścik spod blatu + Akt własności |
| To samo nazwisko | Rachunek za czynsz + Kapelusz z wieszaka |
| Klientem jest córka | Wiadomość od klienta + Karta Leny |
| Spinka dyrektora | Spinka do mankietu + Zdjęcie z jubileuszu |
| Motyw | Raport z audytu + Wydruk z automatu |
| Za co zapłacili Nadii | Umowa Nadii + Karta wyjazdu Pamięci |
| To ja jestem ofiarą | Kapelusz z wieszaka + Tabliczka na tubie |
| Nagranie potwierdza raport | Kaseta „Dla Lenki” + Raport z audytu |

## Miejsca dodatkowe

Cztery miejsca można odwiedzić w dowolnym momencie po otwarciu. Żadne zakończenie ich nie wymaga, a `goal()` w dzienniku o nich nie mówi. O otwarciu informuje komunikat i znacznik przy mapie.

| Miejsce | Otwiera się po | Dowody |
|---|---|---|
| Komisariat | znalezieniu skrzynki bezpieczników | książka dyżurów, klucze z depozytu (po przyznaniu się Kani) |
| Sadowa 12, mieszkanie 3 | zabraniu kluczy z depozytu | trzy bilety, notes Wolskiego (latarka) |
| Willa Halskich | pierwszej rozmowie z Werą w barze | książeczka czekowa (sejf, kod 1206), prawa rękawiczka |
| Cmentarz za torami | wniosku „To ja jestem ofiarą” | kartonik z kwiaciarni, znicz (latarka) |

Nowe dowody działają też w starych przesłuchaniach: `dyzur` i `czek` u Halskiego, `prawa`, `bilety` i `lilie` u Wery. Po wyznaniu Nadii reagują na nie Nadia (`znicz`) i Marek (`notes`). Jeśli Kania zgodzi się zeznawać (`kaniaSw`, rozmowa na cmentarzu), pojawia się na schodach w finale.
