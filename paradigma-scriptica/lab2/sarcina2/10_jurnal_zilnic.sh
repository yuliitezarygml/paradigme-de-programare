#!/bin/bash
# 10. Creeaza zilnic un fisier jurnal cu data curenta in nume
#     si scrie in el ora exacta a rularii.
# Utilizare:  bash 10_jurnal_zilnic.sh
#
# Fiecare zi are fisierul ei, de ex. jurnal_2026-12-06.log.
# Fisierul apare in directorul din care rulezi scriptul.
#
# Ca sa ruleze singur in fiecare zi la 09:00, adauga in crontab
# (comanda: crontab -e) randul:
#   0 9 * * * cd /cale/catre/sarcina2 && bash 10_jurnal_zilnic.sh

data=$(date +%Y-%m-%d)            # data de azi, de ex. 2026-12-06
ora=$(date +%H:%M:%S)             # ora exacta, de ex. 14:05:09
jurnal="jurnal_$data.log"         # numele fisierului jurnal

echo "Scriptul a rulat la ora $ora" >> "$jurnal"    # >> = adauga la sfarsitul fisierului

echo "Conținutul fișierului $jurnal:"
cat "$jurnal"                     # cat = afiseaza continutul fisierului
