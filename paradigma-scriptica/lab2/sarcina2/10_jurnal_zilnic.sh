#!/bin/bash
# 10. Creeaza zilnic un fisier jurnal cu data curenta in nume
#     si scrie in el ora exacta a rularii.
# Utilizare:  ./10_jurnal_zilnic.sh
#
# Fiecare zi are fisierul ei: jurnale/jurnal_2026-12-03.log
# Daca scriptul ruleaza de mai multe ori in aceeasi zi, adaugam randuri noi.
#
# Ca sa ruleze singur in fiecare zi (de ex. la 09:00), adauga in crontab
# (comanda: crontab -e) randul:
#   0 9 * * * /cale/completa/10_jurnal_zilnic.sh

director="$(dirname "$0")/jurnale"   # folderul "jurnale" de langa script
mkdir -p "$director"

data=$(date +%Y-%m-%d)
ora=$(date +%H:%M:%S)
jurnal="$director/jurnal_$data.log"

echo "Scriptul a rulat la ora $ora" >> "$jurnal"    # >> = adauga la sfarsit

echo "Am scris în $jurnal:"
cat "$jurnal"
