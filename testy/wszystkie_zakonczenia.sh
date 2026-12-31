#!/bin/bash
# Przechodzi grę do każdego z 10 zakończeń, raz krótką drogą i raz ze wszystkimi dodatkowymi miejscami.
# Uruchom z głównego folderu: testy/wszystkie_zakonczenia.sh [ile naraz]. Potrzebny program „godot” w wersji 4.7.
cd "$(dirname "$0")/.." || exit 1
D=$(mktemp -d)
for e in wypadek umowa kobieta maszyna nazwisko wolski lena swiadek wera zona; do echo "$e"; echo "$e,nowe"; done |
	xargs -P "${1:-4}" -I{} sh -c 'timeout 300 godot --headless --path . testy/uruchom.tscn --fixed-fps 60 -- testy/przejscie.gd $(echo {} | tr , " ") > '"$D"'/{}.log 2>&1'
grep -hE "^OK|^ZLE|^stan" "$D"/*.log | sort | uniq -c
echo "Dobrze: $(grep -lE '^OK' "$D"/*.log | wc -l) z 20. Błędy:"
grep -hE "BRAK|NIE ODKRYTO|ZA D|ERROR" "$D"/*.log | grep -vE "still in use" | sort | uniq -c | sort -rn | head -20
