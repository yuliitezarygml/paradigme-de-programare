#!/bin/bash
# 8. Primeste un nume de fisier si ii schimba extensia in .bak
# Utilizare:  ./08_schimba_extensia.sh fisier
#   ex: raport.txt -> raport.bak,   notite -> notite.bak

fisier="$1"

if [ -z "$fisier" ]; then
    echo "Utilizare: $0 fisier"
    exit 1
fi
if [ ! -f "$fisier" ]; then
    echo "Fișierul '$fisier' nu există."
    exit 1
fi

nume=$(basename "$fisier")
if [[ "$nume" == *.* ]]; then
    nou="${fisier%.*}.bak"        # ${fisier%.*} = numele fara ultima extensie
else
    nou="$fisier.bak"             # fisierul nu avea extensie
fi

if [ -e "$nou" ]; then
    echo "Există deja '$nou'. Nu îl suprascriu."
    exit 1
fi

mv "$fisier" "$nou"
echo "Am redenumit '$fisier' în '$nou'."
