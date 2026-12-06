#!/bin/bash
# 1. Verifica daca un fisier exista si afiseaza un mesaj.
# Utilizare:  bash 01_exista_fisier.sh nume_fisier

fisier="$1"                       # $1 = primul argument dat scriptului

if [ -f "$fisier" ]; then         # -f = exista si este fisier
    echo "Fișierul '$fisier' există."
else
    echo "Fișierul '$fisier' NU există."
fi
