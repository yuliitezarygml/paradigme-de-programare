#!/bin/bash
# 7. Parcurge o lista de fisiere, afiseaza marimea fiecaruia in octeti
#    si la final marimea totala.
# Utilizare:  bash 07_marimi_fisiere.sh fisier1 fisier2 ...
#   (toate fisierele din directorul curent:  bash 07_marimi_fisiere.sh * )

total=0
for fisier in "$@"; do            # "$@" = toate argumentele, pe rand
    if [ -f "$fisier" ]; then     # -f = exista si este fisier
        # wc -c = numara octetii din fisier;  tr -d ' ' = sterge spatiile din raspuns
        marime=$(wc -c < "$fisier" | tr -d ' ')
        echo "$fisier: $marime octeți"
        total=$((total + marime))          # $(( )) = calcul cu numere
    else
        echo "$fisier: nu este un fișier"
    fi
done

echo "Total: $total octeți"
