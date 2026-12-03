#!/bin/bash
# 4. Afiseaza toate fisierele .txt dintr-un director dat ca argument.
# Utilizare:  ./04_fisiere_txt.sh director

director="$1"

if [ -z "$director" ]; then
    echo "Utilizare: $0 director"
    exit 1
fi
if [ ! -d "$director" ]; then
    echo "Directorul '$director' nu există."
    exit 1
fi

echo "Fișierele .txt din '$director':"
numar=0
for fisier in "$director"/*.txt; do
    if [ -f "$fisier" ]; then
        echo "  $(basename "$fisier")"
        numar=$((numar + 1))
    fi
done

if [ $numar -eq 0 ]; then         # -eq = egal (pentru numere)
    echo "  (niciun fișier .txt)"
fi
