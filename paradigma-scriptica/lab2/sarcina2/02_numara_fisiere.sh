#!/bin/bash
# 2. Numara cate fisiere sunt in directorul curent (fara directoare).
# Utilizare:  ./02_numara_fisiere.sh

numar=0
for element in *; do             # * = tot ce este in directorul curent
    if [ -f "$element" ]; then
        numar=$((numar + 1))
    fi
done

echo "În directorul $(pwd) sunt $numar fișiere."
