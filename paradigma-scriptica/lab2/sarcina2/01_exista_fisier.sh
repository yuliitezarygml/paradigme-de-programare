#!/bin/bash
# 1. Verifica daca un fisier exista si afiseaza un mesaj.
# Utilizare:  ./01_exista_fisier.sh nume_fisier

fisier="$1"                       # $1 = primul argument dat scriptului

if [ -z "$fisier" ]; then         # -z = textul este gol
    echo "Utilizare: $0 nume_fisier"
    exit 1
fi

if [ -f "$fisier" ]; then         # -f = exista si este fisier
    echo "Fișierul '$fisier' există."
elif [ -d "$fisier" ]; then       # -d = exista si este director
    echo "'$fisier' există, dar este un director, nu un fișier."
else
    echo "Fișierul '$fisier' NU există."
fi
