# Lucrarea de laborator 2 - Paradigma functionala (Probleme de sah)
#
# Regula principala: NU folosim bucle (for / while), doar RECURSIE.
#
# Cum tinem minte tabla:
#   - tabla are N x N patratele (N = 8)
#   - un patratel este o lista [rand, coloana], numarate de la 0 la 7
#     ([0, 0] este coltul din stanga-sus, [7, 7] este coltul din dreapta-jos)
#   - o plasare este o lista de patratele pe care stau figurile
#
# Ce apare din Python in acest fisier:
#   p[0], p[1]     randul si coloana patratelului p
#   L[0]           primul element din lista L
#   L[1:]          lista L fara primul element
#   L[-1]          ultimul element din lista L
#   [1, 2] + [3]   lipim doua liste -> [1, 2, 3]
#   len(L)         cate elemente are lista L
#   x in L         adevarat daca x se gaseste in lista L
#   abs(x)         numarul x fara semn: abs(-3) -> 3
#   a % b          restul impartirii lui a la b: 6 % 4 -> 2
#   and, or, not   "si", "sau", "nu"
#   str(5)         transforma numarul in text: "5"
#   "\n"           trecere la rand nou intr-un text

N = 8


# ============================================================
# Cum ataca figurile
# ============================================================
# a si b sunt doua patratele. Functia intoarce True (adevarat)
# daca figura de pe patratelul a ataca patratelul b.


# Turnul: acelasi rand sau aceeasi coloana
def ataca_turn(a, b):
    return a[0] == b[0] or a[1] == b[1]


# Nebunul: aceeasi diagonala (distanta pe randuri = distanta pe coloane)
def ataca_nebun(a, b):
    return abs(a[0] - b[0]) == abs(a[1] - b[1])


# Regina: ca turnul sau ca nebunul
def ataca_regina(a, b):
    return ataca_turn(a, b) or ataca_nebun(a, b)


# Calul: saritura in forma de L (1 intr-o directie si 2 in cealalta)
def ataca_cal(a, b):
    dr = abs(a[0] - b[0])
    dc = abs(a[1] - b[1])
    return (dr == 1 and dc == 2) or (dr == 2 and dc == 1)


# ============================================================
# Cautarea plasarilor (aceeasi functie pentru toate figurile)
# ============================================================


# Verifica daca patratelul p este liber: nicio figura deja plasata nu il ataca.
# "ataca" este una dintre functiile de mai sus (de exemplu ataca_turn).
def e_liber(p, plasate, ataca):
    if plasate == []:
        return True
    if ataca(plasate[0], p):
        return False
    return e_liber(p, plasate[1:], ataca)


# Ideea comuna pentru toate figurile:
#   impartim tabla in GRUPURI de patratele, astfel incat in fiecare grup
#   sa incapa cel mult o figura (de exemplu, la turnuri un grup = un rand).
#   Numarul maxim de figuri = numarul de grupuri: cate o figura in fiecare grup.
#
# plaseaza(grupuri, plasate, ataca) intoarce lista tuturor plasarilor.
#   grupuri - grupurile in care inca nu am pus nimic
#   plasate - figurile puse pana acum
#
# Luam primul patratel p din primul grup si avem doua variante:
#   cu_p   - punem figura pe p (daca e liber) si trecem la grupurile urmatoare
#   fara_p - nu punem figura pe p si incercam restul patratelelor din grup
def plaseaza(grupuri, plasate, ataca):
    if grupuri == []:
        return [plasate]  # am pus cate o figura in fiecare grup -> o plasare gata
    grup = grupuri[0]
    if grup == []:
        return []  # in acest grup nu am reusit sa punem nimic -> drum gresit
    p = grup[0]
    fara_p = plaseaza([grup[1:]] + grupuri[1:], plasate, ataca)
    if e_liber(p, plasate, ataca):
        cu_p = plaseaza(grupuri[1:], plasate + [p], ataca)
        return cu_p + fara_p
    return fara_p


# ============================================================
# 2. Turnuri si 4. Regine
# ============================================================
# Doua turnuri (sau doua regine) pe acelasi rand se ataca.
# Deci un grup = un rand. Sunt 8 randuri -> maxim 8 figuri.


# Patratelele randului r, incepand cu coloana c:
#    patratele_rand(2, 0) -> [[2, 0], [2, 1], [2, 2], ..., [2, 7]]
def patratele_rand(r, c):
    if c == N:
        return []
    return [[r, c]] + patratele_rand(r, c + 1)


# Lista tuturor randurilor, incepand cu randul r
def randuri(r):
    if r == N:
        return []
    return [patratele_rand(r, 0)] + randuri(r + 1)


def turnuri():
    return plaseaza(randuri(0), [], ataca_turn)


def regine():
    return plaseaza(randuri(0), [], ataca_regina)


# ============================================================
# 1. Nebuni
# ============================================================
# Diagonala "/" cu numarul d contine patratelele cu rand + coloana = d.
# Sunt 15 astfel de diagonale (d = 0, 1, ..., 14).
# Doi nebuni pe aceeasi diagonala se ataca, deci un grup = o diagonala.
#
# Diagonalele 0 si 14 au cate un singur patratel: colturile [0, 0] si [7, 7].
# Aceste doua colturi se ataca intre ele, deci le punem in acelasi grup.
# Raman 14 grupuri -> maxim 14 nebuni.


# Patratelele diagonalei d, incepand cu randul r:
#    diagonala(2, 0) -> [[0, 2], [1, 1], [2, 0]]
def diagonala(d, r):
    if r == N:
        return []
    c = d - r
    if 0 <= c < N:
        return [[r, c]] + diagonala(d, r + 1)
    return diagonala(d, r + 1)


# Lista diagonalelor de la d pana la 13 (fara cele doua colturi)
def diagonale(d):
    if d == 2 * N - 2:
        return []
    return [diagonala(d, 0)] + diagonale(d + 1)


def nebuni():
    colturi = [[0, 0], [N - 1, N - 1]]
    return plaseaza([colturi] + diagonale(1), [], ataca_nebun)


# ============================================================
# 3. Cai
# ============================================================
# Impartim tabla in 32 de perechi de patratele care se ataca intre ele
# prin saritura calului. Un grup = o pereche -> maxim 32 de cai.
#
# Perechea patratelului [r, c] se afla pe randul urmator:
#   in coloanele 0, 1, 4, 5 -> cu doua coloane la dreapta: [r + 1, c + 2]
#   in coloanele 2, 3, 6, 7 -> cu doua coloane la stanga:  [r + 1, c - 2]


def pereche(r, c):
    if c % 4 < 2:
        return [[r, c], [r + 1, c + 2]]
    return [[r, c], [r + 1, c - 2]]


# Lista tuturor perechilor. Mergem pe randurile 0, 2, 4, 6
# (randurile 1, 3, 5, 7 sunt a doua jumatate a perechilor).
def perechi(r, c):
    if r == N:
        return []
    if c == N:
        return perechi(r + 2, 0)
    return [pereche(r, c)] + perechi(r, c + 1)


def cai():
    return plaseaza(perechi(0, 0), [], ataca_cal)


# ============================================================
# 5. Drumul calului
# ============================================================
# Cautam un drum care trece prin fiecare patratel exact o data.
# "drum" este lista patratelelor prin care calul a trecut deja.
#
# Regula lui Warnsdorff: calul sare mereu in patratelul din care
# are cele mai putine iesiri (mutari libere mai departe).
# Cu ordinea sariturilor de mai jos, regula gaseste drumul pe tabla 8 x 8
# din oricare patratel de start (am verificat toate cele 64).

# Cele 8 sarituri ale calului: [cate randuri, cate coloane]
SARITURI = [[2, 1], [1, -2], [-2, -1], [-2, 1], [2, -1], [-1, -2], [-1, 2], [1, 2]]


# Verifica daca patratelul p este in interiorul tablei
def pe_tabla(p):
    return 0 <= p[0] < N and 0 <= p[1] < N


# Patratelele in care calul poate sari din p si prin care inca nu a trecut.
# Incercam pe rand fiecare saritura din lista "sarituri".
def mutari(p, drum, sarituri):
    if sarituri == []:
        return []
    s = sarituri[0]
    q = [p[0] + s[0], p[1] + s[1]]
    if pe_tabla(q) and q not in drum:
        return [q] + mutari(p, drum, sarituri[1:])
    return mutari(p, drum, sarituri[1:])


# Cate iesiri are calul daca ajunge in patratelul q
def iesiri(q, drum):
    return len(mutari(q, drum, SARITURI))


# Alege din lista de candidati patratelul cu cele mai putine iesiri
def cel_mai_bun(candidati, drum):
    if len(candidati) == 1:
        return candidati[0]
    primul = candidati[0]
    din_rest = cel_mai_bun(candidati[1:], drum)
    if iesiri(primul, drum) <= iesiri(din_rest, drum):
        return primul
    return din_rest


# Prelungeste drumul cu cate o saritura, pana trece prin toate patratelele.
# Intoarce None daca drumul s-a blocat.
def cauta_drum(drum):
    if len(drum) == N * N:
        return drum
    candidati = mutari(drum[-1], drum, SARITURI)
    if candidati == []:
        return None
    return cauta_drum(drum + [cel_mai_bun(candidati, drum)])


# ============================================================
# Desenarea tablei
# ============================================================
# Ambele functii merg patratel cu patratel: [r, c], apoi [r, c + 1], ...
# Cand randul s-a terminat (c == N), trec la randul urmator.


# Tabla cu figuri: litera figurii unde sta o figura, punct in rest
def deseneaza(plasate, litera, r, c):
    if r == N:
        return ""
    if c == N:
        return "\n" + deseneaza(plasate, litera, r + 1, 0)
    if [r, c] in plasate:
        return "  " + litera + deseneaza(plasate, litera, r, c + 1)
    return "  ." + deseneaza(plasate, litera, r, c + 1)


# Tabla cu drumul calului: in fiecare patratel scriem a cata mutare este
def deseneaza_drum(drum, r, c):
    if r == N:
        return ""
    if c == N:
        return "\n" + deseneaza_drum(drum, r + 1, 0)
    numar = drum.index([r, c]) + 1  # pozitia patratelului in drum
    if numar < 10:
        text = "  " + str(numar)
    else:
        text = " " + str(numar)
    return text + deseneaza_drum(drum, r, c + 1)


# ============================================================
# Exemple de rulare
# ============================================================


# Afiseaza cate plasari am gasit si deseneaza primele doua
def afiseaza(titlu, plasari, litera):
    print()
    print(titlu)
    print("   Numarul maxim de figuri:  ", len(plasari[0]))
    print("   Numarul de plasari gasite:", len(plasari))
    print("   Primele doua plasari:")
    print(deseneaza(plasari[0], litera, 0, 0))
    print(deseneaza(plasari[1], litera, 0, 0))


print("Paradigma Funcțională - Lucrarea de laborator 2 (Probleme de șah)")

afiseaza("1. Nebuni (N)", nebuni(), "N")
afiseaza("2. Turnuri (T)", turnuri(), "T")
afiseaza("3. Cai (C)", cai(), "C")
afiseaza("4. Regine (R)", regine(), "R")

print()
print("5. Drumul calului (pornim din coltul stanga-sus)")
print("   Numarul din patratel = a cata mutare este.")
print(deseneaza_drum(cauta_drum([[0, 0]]), 0, 0))
