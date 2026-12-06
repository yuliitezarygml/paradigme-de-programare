#!/bin/bash
# 7. Parcurge o lista de fisiere, afiseaza marimea fiecaruia in octeti
#    si la final marimea totala.
# Utilizare:  ./07_marimi_fisiere.sh fisier1 fisier2 ...
#             (fara argumente: toate fisierele din directorul curent)

if [ $# -eq 0 ]; then             # $# = cate argumente am primit
    set -- *                      # lista devine: toate fisierele din director
fi

total=0
for fisier in "$@"; do            # "$@" = toate argumentele, pe rand
    if [ -f "$fisier" ]; then
        marime=$(wc -c < "$fisier" | tr -d ' ')     # numarul de octeti
        echo "$fisier: $marime octeți"
        total=$((total + marime))
    elif [ ! -d "$fisier" ]; then
        echo "$fisier: nu există"
    fi
done

echo "----------------------------"
echo "Total: $total octeți"
