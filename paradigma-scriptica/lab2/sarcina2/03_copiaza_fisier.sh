#!/bin/bash
# 3. Copiaza un fisier in alt director, doar daca fisierul exista.
# Utilizare:  bash 03_copiaza_fisier.sh fisier director

fisier="$1"                       # $1 = primul argument
director="$2"                     # $2 = al doilea argument

if [ -f "$fisier" ]; then         # -f = exista si este fisier
    if [ -d "$director" ]; then   # -d = exista si este director
        cp "$fisier" "$director"  # cp = copiaza
        echo "Am copiat '$fisier' în '$director'."
    else
        echo "Directorul '$director' nu există. Nu copiez nimic."
    fi
else
    echo "Fișierul '$fisier' nu există. Nu copiez nimic."
fi
