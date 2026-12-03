# Lucrarea de laborator 1 - Paradigma procedurala
# Procedurile care prelucreaza textul.
#
# Paradigma procedurala: programul este impartit in proceduri (functii),
# fiecare procedura face un singur lucru, iar programul principal le apeleaza
# una dupa alta. Folosim variabile, bucle (for / while) si conditii (if).


# ============================================================
# Proceduri ajutatoare
# ============================================================

# Este caracterul o litera sau o cifra? (cu diacritice: ă, â, î, ș, ț)
def este_litera(c):
    return c.isalnum()


# Imparte textul in cuvinte (cu litere mici).
#    "Ana are mere." -> ["ana", "are", "mere"]
def imparte_in_cuvinte(text):
    cuvinte = []
    cuvant = ""
    for c in text:
        if este_litera(c) or (c == "-" and cuvant != ""):
            cuvant = cuvant + c.lower()
        else:
            if cuvant != "":
                cuvinte.append(cuvant.strip("-"))
                cuvant = ""
    if cuvant != "":
        cuvinte.append(cuvant.strip("-"))
    return cuvinte


# Imparte textul in linii si scoate liniile goale.
def imparte_in_linii(text):
    linii = []
    for linie in text.split("\n"):
        if linie.strip() != "":
            linii.append(linie.strip())
    return linii


# ============================================================
# a. Cautarea celui mai frecvent cuvant sau expresie
# ============================================================

# Calculeaza de cate ori apare fiecare cuvant (sau expresie).
# lungime = cate cuvinte are expresia: 1 = un cuvant, 2 = doua cuvinte la rand, ...
#    frecventa("a b a b", 2) -> {"a b": 2, "b a": 1}
def calculeaza_frecventa(text, lungime):
    cuvinte = imparte_in_cuvinte(text)
    frecventa = {}
    for i in range(len(cuvinte) - lungime + 1):
        expresie = " ".join(cuvinte[i:i + lungime])
        if expresie in frecventa:
            frecventa[expresie] = frecventa[expresie] + 1
        else:
            frecventa[expresie] = 1
    return frecventa


# Gaseste cuvantul (lungime = 1) sau expresia (lungime >= 2) care apare cel mai des.
# Intoarce perechea (cuvant_sau_expresie, numar_aparitii).
def gaseste_cel_mai_frecvent(text, lungime=1):
    frecventa = calculeaza_frecventa(text, lungime)
    cel_mai_frecvent = ""
    maxim = 0
    for expresie in frecventa:
        if frecventa[expresie] > maxim:
            maxim = frecventa[expresie]
            cel_mai_frecvent = expresie
    return cel_mai_frecvent, maxim


# Cate ori apare o expresie data de utilizator (ex: "paradigma procedurala").
def numara_expresie(text, expresie):
    cuvinte_cautate = imparte_in_cuvinte(expresie)
    if len(cuvinte_cautate) == 0:
        return 0
    frecventa = calculeaza_frecventa(text, len(cuvinte_cautate))
    cheie = " ".join(cuvinte_cautate)
    if cheie in frecventa:
        return frecventa[cheie]
    return 0


# ============================================================
# b. Hash-ul textului
# ============================================================

# Algoritmul DJB2: pornim de la 5381 si pentru fiecare caracter
# facem hash = hash * 33 + codul caracterului.
# Pastram doar 32 de biti (% 2**32), ca numarul sa nu creasca la infinit.
def hash_text(sir):
    h = 5381
    for c in sir:
        h = (h * 33 + ord(c)) % (2 ** 32)
    return h


# Varianta cea mai simpla: suma codurilor ASCII.
def hash_suma_ascii(sir):
    suma = 0
    for c in sir:
        suma = suma + ord(c)
    return suma


# ============================================================
# c. Codificarea si decodificarea textului
# ============================================================
# Deplasam fiecare caracter cu "cheie" pozitii in tabelul ASCII.
# Lucram doar cu caracterele vizibile (codurile 32..126) si ne intoarcem
# la inceput cand trecem de capat (ca la cifrul lui Cezar).
# Celelalte caractere (linie noua, diacritice) raman neschimbate.

PRIMUL = 32
ULTIMUL = 126
NUMAR = ULTIMUL - PRIMUL + 1   # 95 de caractere


def deplaseaza_caracter(c, cheie):
    cod = ord(c)
    if cod < PRIMUL or cod > ULTIMUL:
        return c
    cod_nou = (cod - PRIMUL + cheie) % NUMAR + PRIMUL
    return chr(cod_nou)


def codifica_text(text, cheie=3):
    rezultat = ""
    for c in text:
        rezultat = rezultat + deplaseaza_caracter(c, cheie)
    return rezultat


def decodifica_text(text, cheie=3):
    rezultat = ""
    for c in text:
        rezultat = rezultat + deplaseaza_caracter(c, -cheie)
    return rezultat


# ============================================================
# d. Analiza propozitiilor
# ============================================================

# Imparte textul in propozitii. O propozitie se termina cu . ! sau ?
def imparte_in_propozitii(text):
    propozitii = []
    propozitie = ""
    for c in text:
        if c == "\n":
            c = " "
        propozitie = propozitie + c
        if c == "." or c == "!" or c == "?":
            if len(imparte_in_cuvinte(propozitie)) > 0:
                propozitii.append(propozitie.strip())
            propozitie = ""
    if len(imparte_in_cuvinte(propozitie)) > 0:
        propozitii.append(propozitie.strip())
    return propozitii


# Lungimea medie a propozitiilor, in cuvinte.
def lungime_medie_propozitii(propozitii):
    if len(propozitii) == 0:
        return 0
    total = 0
    for p in propozitii:
        total = total + len(imparte_in_cuvinte(p))
    return total / len(propozitii)


# Propozitia cu cele mai multe cuvinte.
def propozitia_cea_mai_lunga(propozitii):
    cea_mai_lunga = ""
    maxim = 0
    for p in propozitii:
        numar = len(imparte_in_cuvinte(p))
        if numar > maxim:
            maxim = numar
            cea_mai_lunga = p
    return cea_mai_lunga


# ============================================================
# e. Statistica textuala
# ============================================================

def numar_cuvinte(text):
    return len(imparte_in_cuvinte(text))


def numar_caractere(text):
    return len(text)


def numar_caractere_fara_spatii(text):
    numar = 0
    for c in text:
        if c != " " and c != "\n" and c != "\t":
            numar = numar + 1
    return numar


# splitlines() nu numara linia goala de dupa ultimul "Enter".
def numar_linii(text):
    return len(text.splitlines())


def numar_cuvinte_unice(text):
    unice = []
    for cuvant in imparte_in_cuvinte(text):
        if cuvant not in unice:
            unice.append(cuvant)
    return len(unice)


# ============================================================
# f. Sortarea liniilor (propozitiilor) dupa lungime
# ============================================================
# Sortare prin insertie, scrisa de mana: luam pe rand fiecare element
# si il mutam la stanga cat timp elementul din stanga este mai lung.

def sorteaza_dupa_lungime(lista):
    rezultat = list(lista)          # copie, ca sa nu stricam lista primita
    for i in range(1, len(rezultat)):
        element = rezultat[i]
        j = i - 1
        while j >= 0 and len(rezultat[j]) > len(element):
            rezultat[j + 1] = rezultat[j]
            j = j - 1
        rezultat[j + 1] = element
    return rezultat
