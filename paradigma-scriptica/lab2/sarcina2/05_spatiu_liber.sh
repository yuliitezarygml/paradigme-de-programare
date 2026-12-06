#!/bin/bash
# 5. Verifica spatiul liber pe disc si avertizeaza daca e sub 1 GB.
# Utilizare:  bash 05_spatiu_liber.sh

# df -k /          = tabelul cu spatiul de pe discul principal, in KB
# tail -1          = pastreaza doar ultimul rand din tabel
# awk '{print $4}' = pastreaza doar coloana 4 (spatiul liber)
liber_kb=$(df -k / | tail -1 | awk '{print $4}')
liber_gb=$((liber_kb / 1024 / 1024))       # din KB in GB

echo "Spațiu liber pe disc: $liber_gb GB"

if [ "$liber_kb" -lt 1048576 ]; then       # -lt = mai mic decat;  1 GB = 1048576 KB
    echo "ATENȚIE: mai puțin de 1 GB liber!"
else
    echo "Spațiu suficient (peste 1 GB)."
fi
