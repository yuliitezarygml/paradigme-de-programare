#!/bin/bash
# 9. Monitorizeaza un proces si afiseaza "Proces activ" daca ruleaza.
# Verifica la fiecare cateva secunde, pana apesi Ctrl+C.
# Utilizare:  ./09_monitorizeaza_proces.sh nume_proces [secunde]
#   ex: ./09_monitorizeaza_proces.sh Finder
#       ./09_monitorizeaza_proces.sh Safari 2

proces="$1"
pauza="${2:-3}"                   # implicit verificam la 3 secunde

if [ -z "$proces" ]; then
    echo "Utilizare: $0 nume_proces [secunde]"
    exit 1
fi

echo "Monitorizez procesul '$proces' (la fiecare $pauza s). Oprire: Ctrl+C"
while true; do
    ora=$(date +%H:%M:%S)
    if pgrep -x "$proces" > /dev/null; then     # pgrep gaseste procesul dupa nume
        echo "[$ora] Proces activ"
    else
        echo "[$ora] Procesul '$proces' NU rulează"
    fi
    sleep "$pauza"
done
