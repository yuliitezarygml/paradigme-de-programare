#!/bin/bash
# 2. Numara cate fisiere sunt in directorul curent (fara directoare).
# Utilizare:  bash 02_numara_fisiere.sh

numar=0
for element in *; do              # * = tot ce este in directorul curent
    if [ -f "$element" ]; then    # -f = este fisier (nu director)
        numar=$((numar + 1))      # $(( )) = calcul cu numere
    fi
done

echo "În directorul curent sunt $numar fișiere."
