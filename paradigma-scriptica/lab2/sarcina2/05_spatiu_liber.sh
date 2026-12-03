#!/bin/bash
# 5. Verifica spatiul liber pe disc si avertizeaza daca e sub 1 GB.
# Utilizare:  ./05_spatiu_liber.sh [director]   (implicit: discul principal /)

director="${1:-/}"                # daca nu s-a dat argument, folosim /

# df -k = spatiul in kilobytes. Randul 2, coloana 4 = spatiul disponibil.
liber_kb=$(df -k "$director" | awk 'NR==2 {print $4}')
liber_mb=$((liber_kb / 1024))
limita_kb=$((1024 * 1024))       # 1 GB = 1024 * 1024 KB

echo "Spațiu liber pe discul cu '$director': $liber_mb MB ($((liber_mb / 1024)) GB)"

if [ "$liber_kb" -lt "$limita_kb" ]; then    # -lt = mai mic decat
    echo "⚠️  ATENȚIE: mai puțin de 1 GB liber!"
else
    echo "✔ Spațiu suficient (peste 1 GB)."
fi
