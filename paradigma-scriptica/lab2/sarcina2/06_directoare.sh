#!/bin/bash
# 6. Afiseaza toate directoarele din directorul selectat.
# Utilizare:  bash 06_directoare.sh director
#   (pentru directorul curent:  bash 06_directoare.sh . )

director="$1"                     # $1 = primul argument dat scriptului

if [ -d "$director" ]; then       # -d = exista si este director
    echo "Directoarele din '$director':"
    for element in "$director"/*; do       # * = tot ce este in director
        if [ -d "$element" ]; then
            echo "$element"
        fi
    done
else
    echo "Directorul '$director' nu există."
fi
