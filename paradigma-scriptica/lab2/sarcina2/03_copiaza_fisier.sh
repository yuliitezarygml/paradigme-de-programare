#!/bin/bash
# 3. Copiaza un fisier in alt director, doar daca fisierul exista.
# Utilizare:  ./03_copiaza_fisier.sh fisier director_destinatie

fisier="$1"
director="$2"

if [ -z "$fisier" ] || [ -z "$director" ]; then
    echo "Utilizare: $0 fisier director_destinatie"
    exit 1
fi

if [ ! -f "$fisier" ]; then       # ! = NU
    echo "Fișierul '$fisier' nu există. Nu copiez nimic."
    exit 1
fi

if [ ! -d "$director" ]; then
    echo "Directorul '$director' nu există, îl creez."
    mkdir -p "$director"
fi

cp "$fisier" "$director/"
echo "Am copiat '$fisier' în '$director/'."
