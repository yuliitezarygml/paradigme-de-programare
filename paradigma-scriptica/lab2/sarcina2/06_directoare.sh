#!/bin/bash
# 6. Afiseaza toate directoarele din directorul selectat.
# Utilizare:  ./06_directoare.sh [director]   (implicit: directorul curent)

director="${1:-.}"

if [ ! -d "$director" ]; then
    echo "Directorul '$director' nu există."
    exit 1
fi

echo "Directoarele din '$director':"
numar=0
for element in "$director"/*; do
    if [ -d "$element" ]; then
        echo "  📁 $(basename "$element")"
        numar=$((numar + 1))
    fi
done
echo "Total: $numar directoare."
