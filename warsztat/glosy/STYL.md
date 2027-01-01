# Głosy lektora

Od 31.12.2026 wszystkie kwestie mówi Chatterbox Multilingual (`chatterbox-tts` 0.1.7, Resemble AI, MIT), po polsku. Barwy głosów bierze z `glosy-wzorcowe/` (nagrane Supertonicem 3).

- `lektor.py część ile_części folder [klucze]` nagrywa brakujące kwestie ze `spis.json`, po 12 naraz (`paczka.py`). Głos, ekspresja i tempo każdej postaci są w tabeli `E`. `PROBA=2` daje inne podejście do tej samej kwestii.
- Wymaga: `setuptools<81`, `HF_HUB_DISABLE_XET=1` przy pobieraniu modelu, 16 GB pamięci na dwa procesy naraz. Bez karty graficznej ok. 6 kwestii na minutę.
- Obróbkę i głośność (ok. −16 LUFS) robi `zapis()` w `nagraj.py`. Cztery kwestie klienta (`K`) są potem zwolnione: ffmpeg `atempo=0.84`.
- `sprawdz.py` porównuje nagranie z tekstem (Whisper small), `alt.sh` i `wybor.py` nagrywają słabe od nowa i wybierają najlepsze. Ścieżki w tych trzech są z naszego komputera.
- `node testy/glosy.cjs` (w folderze `przegladarka/`, po złożeniu gry) dekoduje wszystkie nagrania w przeglądarce.
- Gotowe mp3 skopiuj do `dzwiek/glosy/` (Godot) i `przegladarka/dzwiek/glosy/`.
- Krótkie napisy przycisków wychodzą najsłabiej.

## Rozmowa przez telefon

Dwie kwestie Leny z rozmowy telefonicznej (`rtveip6ru`, `ed486w160`) mają nałożony efekt słuchawki: pasmo 300–3400 Hz i cichy szum linii ok. 38 dB pod głosem. Przy ponownym nagrywaniu trzeba go nałożyć jeszcze raz.
