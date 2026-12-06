#!/bin/bash
# 4. Afiseaza toate fisierele .txt dintr-un director dat ca argument.
# Utilizare:  bash 04_fisiere_txt.sh director

director="$1"                     # $1 = primul argument dat scriptului

if [ -d "$director" ]; then       # -d = exista si este director
    echo "Fișierele .txt din '$director':"
    for fisier in "$director"/*.txt; do    # *.txt = tot ce se termina cu .txt
        if [ -f "$fisier" ]; then          # -f = este fisier
            echo "$fisier"
        fi
    done
else
    echo "Directorul '$director' nu există."
fi
