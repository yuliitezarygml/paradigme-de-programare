# Lucrarea de laborator 1 - Paradigma procedurala
# Procedurile care prelucreaza textul (punctele a - f).
#
# Paradigma procedurala: programul este impartit in proceduri (functii).
# Fiecare procedura face un singur lucru. Folosim variabile, bucle si conditii.
#
# Ce apare din Python in acest fisier:
#   def nume(a, b):       definim o procedura cu parametrii a si b
#   return valoare        procedura intoarce rezultatul si se opreste
#   if / else             "daca" / "altfel"
#   for c in text:        bucla: c ia pe rand fiecare caracter din text
#   for i in range(3):    bucla: i ia pe rand valorile 0, 1, 2
#   range(1, 3)           valorile 1, 2 (pornim de la 1, ne oprim inainte de 3)
#   lista = []            lista goala
#   lista.append(x)       adauga x la sfarsitul listei
#   lista[0]              primul element din lista
#   len(x)                cate elemente are lista x (sau cate caractere are textul x)
#   dictionar = {}        dictionar gol: tine perechi cheie -> valoare
#   dictionar[cheie]      valoarea pastrata pentru cheia data
#   x in y                adevarat daca x se gaseste in y
#   ord("a") -> 97        codul unui caracter;  chr(97) -> "a" face invers
#   a % b                 restul impartirii lui a la b
#   text.lower()          textul cu litere mici
#   text.strip()          textul fara spatiile de la inceput si de la sfarsit
#   text.split()          taie textul in bucati dupa spatii si intoarce o lista
#   "\n"                  trecere la rand nou


# ============================================================
# Proceduri ajutatoare
# ============================================================


# Imparte textul in cuvinte, cu litere mici.
#    imparte_in_cuvinte("Ana are mere.") -> ["ana", "are", "mere"]
# Tot ce nu este litera sau cifra devine spatiu, apoi taiem textul dupa spatii.
def imparte_in_cuvinte(text):
    curat = ""
    for c in text.lower():
        if c.isalnum():  # este litera sau cifra?
            curat = curat + c
        else:
            curat = curat + " "
    return curat.split()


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


# Calculeaza de cate ori apare fiecare cuvant sau expresie.
# lungime = cate cuvinte are expresia: 1 = un cuvant, 2 = doua cuvinte la rand.
#    calculeaza_frecventa("a b a b", 1) -> {"a": 2, "b": 2}
#    calculeaza_frecventa("a b a b", 2) -> {"a b": 2, "b a": 1}
def calculeaza_frecventa(text, lungime):
    cuvinte = imparte_in_cuvinte(text)
    frecventa = {}
    for i in range(len(cuvinte) - lungime + 1):
        # Construim expresia: "lungime" cuvinte la rand, incepand cu cuvantul i
        expresie = cuvinte[i]
        for j in range(1, lungime):
            expresie = expresie + " " + cuvinte[i + j]
        # O numaram in dictionar
        if expresie in frecventa:
            frecventa[expresie] = frecventa[expresie] + 1
        else:
            frecventa[expresie] = 1
    return frecventa


# Gaseste cuvantul (lungime = 1) sau expresia (lungime = 2) care apare cel mai des.
# Intoarce doua valori: expresia si numarul ei de aparitii.
#    gaseste_cel_mai_frecvent("a b a", 1) -> "a", 2
def gaseste_cel_mai_frecvent(text, lungime):
    frecventa = calculeaza_frecventa(text, lungime)
    cel_mai_frecvent = ""
    maxim = 0
    for expresie in frecventa:
        if frecventa[expresie] > maxim:
            maxim = frecventa[expresie]
            cel_mai_frecvent = expresie
    return cel_mai_frecvent, maxim


# ============================================================
# b. Hash-ul textului
# ============================================================


# Hash simplu: suma codurilor tuturor caracterelor.
#    hash_text("ab") -> 97 + 98 = 195
def hash_text(sir):
    suma = 0
    for c in sir:
        suma = suma + ord(c)
    return suma


# ============================================================
# c. Codificarea si decodificarea textului
# ============================================================
# Deplasam fiecare caracter cu "cheie" pozitii in tabelul ASCII.
# Lucram doar cu caracterele vizibile: codurile de la 32 la 126 (95 de caractere).
# Cand trecem de ultimul caracter, ne intoarcem la primul (de aceea "% 95").
# Celelalte caractere (rand nou, litere cu diacritice) raman neschimbate.


#    codifica_text("abc", 3) -> "def"
def codifica_text(text, cheie):
    rezultat = ""
    for c in text:
        cod = ord(c)
        if cod >= 32 and cod <= 126:
            cod = (cod - 32 + cheie) % 95 + 32
        rezultat = rezultat + chr(cod)
    return rezultat


# Decodificarea este deplasarea inapoi, cu aceeasi cheie.
#    decodifica_text("def", 3) -> "abc"
def decodifica_text(text, cheie):
    return codifica_text(text, -cheie)


# ============================================================
# d. Analiza propozitiilor
# ============================================================


# Imparte textul in propozitii. O propozitie se termina cu . ! sau ?
#    imparte_in_propozitii("Ana are mere. Tu ai?") -> ["Ana are mere.", "Tu ai?"]
def imparte_in_propozitii(text):
    propozitii = []
    propozitie = ""
    for c in text:
        if c == "\n":
            c = " "
        propozitie = propozitie + c
        if c == "." or c == "!" or c == "?":
            # Pastram propozitia doar daca are macar un cuvant
            if len(imparte_in_cuvinte(propozitie)) > 0:
                propozitii.append(propozitie.strip())
            propozitie = ""
    # Ultima bucata de text, daca nu se termina cu punct
    if len(imparte_in_cuvinte(propozitie)) > 0:
        propozitii.append(propozitie.strip())
    return propozitii


# Lungimea medie a propozitiilor, in cuvinte:
# (toate cuvintele) impartit la (numarul de propozitii).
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


# splitlines() taie textul in linii
def numar_linii(text):
    return len(text.splitlines())


# Punem intr-o lista fiecare cuvant o singura data, apoi numaram lista.
def numar_cuvinte_unice(text):
    unice = []
    for cuvant in imparte_in_cuvinte(text):
        if cuvant not in unice:
            unice.append(cuvant)
    return len(unice)


# ============================================================
# f. Sortarea liniilor (propozitiilor) dupa lungime
# ============================================================
# Sortarea prin metoda bulelor: comparam doua elemente vecine si,
# daca cel din stanga este mai lung, le schimbam intre ele.
# Repetam pana cand toata lista este in ordine.


def sorteaza_dupa_lungime(lista):
    rezultat = list(lista)  # copie, ca sa nu schimbam lista primita
    n = len(rezultat)
    for i in range(n):
        for j in range(n - 1):
            if len(rezultat[j]) > len(rezultat[j + 1]):
                temp = rezultat[j]
                rezultat[j] = rezultat[j + 1]
                rezultat[j + 1] = temp
    return rezultat
