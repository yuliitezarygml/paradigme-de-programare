# Lucrarea de laborator 2 - Probleme de sah
#
# Reguli ale programarii functionale folosite aici:
#   - nu folosim bucle for / while, in locul lor folosim RECURSIA
#   - nu modificam listele primite, mereu cream o lista noua (lista + [x])
#   - folosim functiile map, filter si lambda
#
# Tabla are N x N patratele. Un patratel este o pereche (rand, coloana),
# randurile si coloanele sunt numerotate de la 0 la N - 1.
# O plasare este o lista de patratele pe care stau figurile.

from itertools import chain

N = 8


# ============================================================
# Functii ajutatoare
# ============================================================

# Uneste o lista de liste intr-o singura lista:
#    uneste([[1, 2], [3], []]) -> [1, 2, 3]
def uneste(liste):
    return list(chain.from_iterable(liste))


# Este patratelul pe tabla?
def pe_tabla(p):
    return 0 <= p[0] < N and 0 <= p[1] < N


# Poate fi pusa o figura noua pe patratelul p?
# Da, daca nicio figura deja pusa nu o ataca (functia "ataca" o primim ca argument).
def e_liber(p, plasate, ataca):
    return not any(map(lambda q: ataca(q, p), plasate))


# Cum ataca fiecare figura (a si b sunt doua patratele):
def ataca_turn(a, b):
    return a[0] == b[0] or a[1] == b[1]          # acelasi rand sau aceeasi coloana

def ataca_nebun(a, b):
    return abs(a[0] - b[0]) == abs(a[1] - b[1])  # aceeasi diagonala

def ataca_regina(a, b):
    return ataca_turn(a, b) or ataca_nebun(a, b)

def ataca_cal(a, b):
    dr = abs(a[0] - b[0])
    dc = abs(a[1] - b[1])
    return (dr == 1 and dc == 2) or (dr == 2 and dc == 1)


# Desenarea tablei. "simbol(p)" spune ce scriem in patratelul p.
def deseneaza(simbol):
    litere = "    " + " ".join(map(lambda c: "%2s" % "abcdefgh"[c], range(N)))
    randuri = list(map(
        lambda r: "  %d " % (N - r) + " ".join(map(lambda c: "%2s" % simbol((r, c)), range(N))),
        range(N)))
    return "\n".join(randuri + [litere])


def deseneaza_plasare(plasate, figura):
    return deseneaza(lambda p: figura if p in plasate else "·")


# ============================================================
# Plasare rand cu rand (pentru turnuri si regine)
# ============================================================
# Doua turnuri (sau regine) pe acelasi rand se ataca, deci pe fiecare rand
# sta cel mult o figura. Numarul maxim este N: cate o figura pe fiecare rand.
#
#    plaseaza(N, plasate)   = [plasate]                      (am terminat)
#    plaseaza(rand, plasate) = pentru fiecare coloana libera c din rand:
#                              plaseaza(rand + 1, plasate + [(rand, c)])

def plaseaza_pe_randuri(rand, plasate, ataca):
    if rand == N:
        return [plasate]
    libere = filter(lambda p: e_liber(p, plasate, ataca),
                    map(lambda c: (rand, c), range(N)))
    return uneste(map(lambda p: plaseaza_pe_randuri(rand + 1, plasate + [p], ataca),
                      libere))


# 2. Turnuri: maxim N = 8
def turnuri():
    return plaseaza_pe_randuri(0, [], ataca_turn)


# 4. Regine: maxim N = 8
def regine():
    return plaseaza_pe_randuri(0, [], ataca_regina)


# ============================================================
# 1. Nebuni
# ============================================================
# Diagonala "/" cu numarul d contine patratelele cu rand + coloana = d.
# Sunt 2N - 1 = 15 astfel de diagonale, pe fiecare sta cel mult un nebun.
# Maximul este 2N - 2 = 14 nebuni, deci exact o diagonala ramane goala.
#
# Mergem diagonala cu diagonala: punem un nebun pe un patratel liber
# sau sarim diagonala (dar avem voie sa sarim doar "sarituri" ori).
# Luam diagonalele de la cele scurte la cele lungi: asa variantele gresite
# se opresc mai devreme si cautarea e mult mai rapida.

def diagonala(d):
    return list(filter(pe_tabla, map(lambda r: (r, d - r), range(N))))


def plaseaza_nebuni(diagonale, plasate, sarituri):
    if len(diagonale) == 0:
        return [plasate]
    libere = filter(lambda p: e_liber(p, plasate, ataca_nebun), diagonala(diagonale[0]))
    cu_nebun = uneste(map(lambda p: plaseaza_nebuni(diagonale[1:], plasate + [p], sarituri),
                          libere))
    fara_nebun = plaseaza_nebuni(diagonale[1:], plasate, sarituri - 1) if sarituri > 0 else []
    return cu_nebun + fara_nebun


def nebuni():
    diagonale = sorted(range(2 * N - 1), key=lambda d: len(diagonala(d)))
    return plaseaza_nebuni(diagonale, [], 1)   # 15 diagonale, 14 nebuni -> o saritura


# ============================================================
# 3. Cai
# ============================================================
# Impartim tabla in blocuri de 2 x 4. In fiecare bloc sunt 4 perechi de
# patratele care se ataca intre ele prin saritura calului:
#
#     A B C D        perechile: A-a, B-b, C-c, D-d
#     c d a b
#
# Pe toata tabla sunt 32 de perechi si in fiecare pereche poate sta cel mult
# un cal. Deci maximul este 32 de cai: exact cate un cal in fiecare pereche.
# Mergem pereche cu pereche si alegem unul dintre cele doua patratele.

def perechi_bloc(r, c):
    return [((r, c),     (r + 1, c + 2)),
            ((r, c + 1), (r + 1, c + 3)),
            ((r, c + 2), (r + 1, c)),
            ((r, c + 3), (r + 1, c + 1))]


PERECHI = uneste(map(lambda r: uneste(map(lambda c: perechi_bloc(r, c), range(0, N, 4))),
                     range(0, N, 2)))


def plaseaza_cai(perechi, plasate):
    if len(perechi) == 0:
        return [plasate]
    libere = filter(lambda p: e_liber(p, plasate, ataca_cal), perechi[0])
    return uneste(map(lambda p: plaseaza_cai(perechi[1:], plasate + [p]), libere))


def cai():
    return plaseaza_cai(PERECHI, [])


# ============================================================
# 5. Drumul calului
# ============================================================
# Cautam un drum care trece prin fiecare patratel o singura data.
# Ca sa gasim drumul repede, incercam mai intai patratelele din care
# calul are cele mai putine mutari libere (regula lui Warnsdorff).
# Daca o alegere nu duce la solutie, ne intoarcem si incercam alta.

SARITURI = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]


def mutari(p, drum):
    urmatoarele = map(lambda s: (p[0] + s[0], p[1] + s[1]), SARITURI)
    return list(filter(lambda q: pe_tabla(q) and q not in drum, urmatoarele))


def cauta_drum(drum):
    if len(drum) == N * N:
        return drum
    candidati = sorted(mutari(drum[-1], drum),
                       key=lambda q: len(mutari(q, drum + [q])))
    rezultate = map(lambda q: cauta_drum(drum + [q]), candidati)
    return next(filter(lambda d: d is not None, rezultate), None)


def drumul_calului(start):
    return cauta_drum([start])


# ============================================================
# Exemple de rulare (afisate in aceeasi ordine ca in enunt)
# ============================================================

print("Paradigma Funcțională - Lucrarea de laborator 2 (Probleme de șah)")
print("Tabla: %d x %d" % (N, N))


def afiseaza(titlu, plasari, figura, cate):
    print()
    print(titlu)
    print("   Numărul maxim de figuri:  ", len(plasari[0]))
    print("   Numărul de plasări găsite:", len(plasari))
    print("   Primele %d plasări:" % cate)
    list(map(lambda p: print(deseneaza_plasare(p, figura) + "\n"), plasari[:cate]))


afiseaza("1. Nebuni — niciun nebun nu atacă alt nebun", nebuni(), "♗", 2)
afiseaza("2. Turnuri — niciun turn nu atacă alt turn", turnuri(), "♖", 2)
afiseaza("3. Cai — niciun cal nu atacă alt cal", cai(), "♘", 2)
afiseaza("4. Regine — nicio regină nu atacă altă regină", regine(), "♕", 2)

print()
print("5. Drumul calului — trece prin fiecare pătrățel o singură dată")
drum = drumul_calului((0, 0))
print("   Pornim din a8. Numărul din pătrățel = a câta mutare este.")
print(deseneaza(lambda p: drum.index(p) + 1))
