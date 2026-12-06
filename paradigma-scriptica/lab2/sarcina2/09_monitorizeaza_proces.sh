#!/bin/bash
# 9. Monitorizeaza un proces si afiseaza "Proces activ" daca ruleaza.
# Verifica la fiecare 3 secunde, pana apesi Ctrl+C.
# Utilizare:  bash 09_monitorizeaza_proces.sh nume_proces
#   ex: bash 09_monitorizeaza_proces.sh Finder

proces="$1"                       # $1 = primul argument dat scriptului

while true; do                    # repeta la nesfarsit (oprire: Ctrl+C)
    pid=$(pgrep -x "$proces")     # pgrep -x = numarul procesului cu acest nume (gol daca nu ruleaza)
    if [ -n "$pid" ]; then        # -n = textul NU este gol
        echo "Proces activ"
    else
        echo "Procesul '$proces' NU rulează"
    fi
    sleep 3                       # asteapta 3 secunde
done
