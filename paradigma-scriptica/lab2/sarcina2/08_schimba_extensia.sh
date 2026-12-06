#!/bin/bash
# 8. Primeste un nume de fisier si ii schimba extensia in .bak
# Utilizare:  bash 08_schimba_extensia.sh fisier
#   ex: raport.txt -> raport.bak,   notite -> notite.bak

fisier="$1"                       # $1 = primul argument dat scriptului

if [ -f "$fisier" ]; then         # -f = exista si este fisier
    director=$(dirname "$fisier")          # directorul in care se afla fisierul
    nume=$(basename "$fisier")             # numele fisierului, fara director
    nou="$director/${nume%.*}.bak"         # ${nume%.*} = numele fara extensie

    if [ -e "$nou" ]; then                 # -e = exista deja ceva cu acest nume
        echo "Există deja '$nou'. Nu îl suprascriu."
    else
        mv "$fisier" "$nou"                # mv = redenumeste
        echo "Am redenumit '$fisier' în '$nou'."
    fi
else
    echo "Fișierul '$fisier' nu există."
fi
