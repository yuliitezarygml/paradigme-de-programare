# Lucrarea de laborator 2 - Probleme de sah
#
# Reguli ale programarii functionale folosite aici:
#   - nu folosim bucle (for / while), in locul lor folosim RECURSIA
#   - nu modificam listele primite (fara .append()), mereu cream o lista noua cu +
#   - lucram doar cu functii simple si recursie (fara map, filter, lambda)
#
# Tabla are N x N patratele. Un patratel este o pereche (rand, coloana),
# unde randurile si coloanele sunt numerotate de la 0 la N - 1.
# O plasare este o lista de patratele pe care stau figurile.

N = 8


# ============================================================
# Functii ajutatoare
# ============================================================


# Verifica daca patratelul p = (rand, coloana) este in interiorul tablei.
def pe_tabla(p):
    rand = p[0]
    coloana = p[1]
    return 0 <= rand < N and 0 <= coloana < N


# Verifica daca putem pune o figura noua pe patratelul p:
# parcurgem lista figurilor deja plasate si vedem daca vreuna il ataca.
def e_liber(p, plasate, ataca):
    if len(plasate) == 0:
        return True
    prima_figura = plasate[0]
    if ataca(prima_figura, p):
        return False
    return e_liber(p, plasate[1:], ataca)


# Cum ataca fiecare figura (a si b sunt doua patratele):
def ataca_turn(a, b):
    # Aceeasi linie sau aceeasi coloana
    return a[0] == b[0] or a[1] == b[1]


def ataca_nebun(a, b):
    # Aceeasi diagonala
    return abs(a[0] - b[0]) == abs(a[1] - b[1])


def ataca_regina(a, b):
    # Regina ataca ca turnul sau ca nebunul
    return ataca_turn(a, b) or ataca_nebun(a, b)


def ataca_cal(a, b):
    # Saritura in forma de L: 1 intr-o directie si 2 in cealalta
    dr = abs(a[0] - b[0])
    dc = abs(a[1] - b[1])
    return (dr == 1 and dc == 2) or (dr == 2 and dc == 1)


# Desenarea tablei. "simbol(p)" spune ce scriem in patratelul p.
def celula_text(valoare):
    s = str(valoare)
    if len(s) == 1:
        return " " + s
    return s


def deseneaza_celule(r, c, simbol):
    if c == N:
        return ""
    text = celula_text(simbol((r, c)))
    return " " + text + deseneaza_celule(r, c + 1, simbol)


def deseneaza_randuri(r, simbol):
    if r == N:
        return ""
    linie = "  " + str(N - r) + deseneaza_celule(r, 0, simbol)
    return linie + "\n" + deseneaza_randuri(r + 1, simbol)


def deseneaza_litere(c):
    if c == N:
        return ""
    litera = "abcdefgh"[c]
    return "  " + litera + deseneaza_litere(c + 1)


def deseneaza(simbol):
    return deseneaza_randuri(0, simbol) + "   " + deseneaza_litere(0)


def deseneaza_plasare(plasate, figura):
    def simbol(p):
        if p in plasate:
            return figura
        return "·"

    return deseneaza(simbol)


# ============================================================
# Plasare rand cu rand (pentru turnuri si regine)
# ============================================================
# Doua turnuri (sau regine) pe acelasi rand se ataca, deci pe fiecare rand
# sta cel mult o figura. Numarul maxim este N = 8: cate o figura pe fiecare rand.


def incearca_coloane(rand, c, plasate, ataca):
    if c == N:
        return []
    p = (rand, c)
    if e_liber(p, plasate, ataca):
        cu_figura = plaseaza_pe_randuri(rand + 1, plasate + [p], ataca)
    else:
        cu_figura = []
    alte_coloane = incearca_coloane(rand, c + 1, plasate, ataca)
    return cu_figura + alte_coloane


def plaseaza_pe_randuri(rand, plasate, ataca):
    if rand == N:
        return [plasate]
    return incearca_coloane(rand, 0, plasate, ataca)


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
# Pornim de la diagonalele scurte din colturi (0 si 14) spre centru (7),
# ca variantele gresite sa se opreasca mai devreme.


def patratele_diagonala(d, r):
    if r == N:
        return []
    p = (r, d - r)
    rest = patratele_diagonala(d, r + 1)
    if pe_tabla(p):
        return [p] + rest
    return rest


def diagonala(d):
    return patratele_diagonala(d, 0)


def ordine_diagonale(stanga, dreapta):
    if stanga > dreapta:
        return []
    if stanga == dreapta:
        return [stanga]
    return [stanga, dreapta] + ordine_diagonale(stanga + 1, dreapta - 1)


def incearca_pe_diagonala(patratele, rest_diagonale, plasate, sarituri):
    if len(patratele) == 0:
        return []
    p = patratele[0]
    if e_liber(p, plasate, ataca_nebun):
        cu_nebun = plaseaza_nebuni(rest_diagonale, plasate + [p], sarituri)
    else:
        cu_nebun = []
    alte_patratele = incearca_pe_diagonala(
        patratele[1:], rest_diagonale, plasate, sarituri
    )
    return cu_nebun + alte_patratele


def plaseaza_nebuni(diagonale, plasate, sarituri):
    if len(diagonale) == 0:
        return [plasate]
    patratele = diagonala(diagonale[0])
    cu_nebun = incearca_pe_diagonala(patratele, diagonale[1:], plasate, sarituri)
    if sarituri > 0:
        fara_nebun = plaseaza_nebuni(diagonale[1:], plasate, sarituri - 1)
    else:
        fara_nebun = []
    return cu_nebun + fara_nebun


def nebuni():
    diagonale = ordine_diagonale(0, 2 * N - 2)
    return plaseaza_nebuni(diagonale, [], 1)  # 15 diagonale, 14 nebuni -> o saritura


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
    return [
        ((r, c), (r + 1, c + 2)),
        ((r, c + 1), (r + 1, c + 3)),
        ((r, c + 2), (r + 1, c)),
        ((r, c + 3), (r + 1, c + 1)),
    ]


def perechi_pe_rand(r, c):
    if c >= N:
        return []
    return perechi_bloc(r, c) + perechi_pe_rand(r, c + 4)


def toate_perechile(r):
    if r >= N:
        return []
    return perechi_pe_rand(r, 0) + toate_perechile(r + 2)


def plaseaza_cai(perechi, plasate):
    if len(perechi) == 0:
        return [plasate]
    p1 = perechi[0][0]
    p2 = perechi[0][1]
    if e_liber(p1, plasate, ataca_cal):
        varianta1 = plaseaza_cai(perechi[1:], plasate + [p1])
    else:
        varianta1 = []
    if e_liber(p2, plasate, ataca_cal):
        varianta2 = plaseaza_cai(perechi[1:], plasate + [p2])
    else:
        varianta2 = []
    return varianta1 + varianta2


def cai():
    return plaseaza_cai(toate_perechile(0), [])


# ============================================================
# 5. Drumul calului
# ============================================================
# Cautam un drum care trece prin fiecare patratel o singura data.
# Ca sa gasim drumul repede, incercam mai intai patratelele din care
# calul are cele mai putine mutari libere (regula lui Warnsdorff).
# Daca o alegere nu duce la solutie, ne intoarcem si incercam alta.

SARITURI = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]


def mutari_din(p, drum, sarituri):
    if len(sarituri) == 0:
        return []
    s = sarituri[0]
    q = (p[0] + s[0], p[1] + s[1])
    rest = mutari_din(p, drum, sarituri[1:])
    if pe_tabla(q) and q not in drum:
        return [q] + rest
    return rest


def mutari(p, drum):
    return mutari_din(p, drum, SARITURI)


def numar_continuari(q, drum):
    return len(mutari(q, drum + [q]))


def insereaza_candidat(q, lista_sortata, drum):
    if len(lista_sortata) == 0:
        return [q]
    if numar_continuari(q, drum) <= numar_continuari(lista_sortata[0], drum):
        return [q] + lista_sortata
    return [lista_sortata[0]] + insereaza_candidat(q, lista_sortata[1:], drum)


def sorteaza_candidati(candidati, drum):
    if len(candidati) == 0:
        return []
    rest_sortat = sorteaza_candidati(candidati[1:], drum)
    return insereaza_candidat(candidati[0], rest_sortat, drum)


def incearca_candidati(candidati, drum):
    if len(candidati) == 0:
        return None
    rezultat = cauta_drum(drum + [candidati[0]])
    if rezultat is not None:
        return rezultat
    return incearca_candidati(candidati[1:], drum)


def cauta_drum(drum):
    if len(drum) == N * N:
        return drum
    candidati = sorteaza_candidati(mutari(drum[-1], drum), drum)
    return incearca_candidati(candidati, drum)


def drumul_calului(start):
    return cauta_drum([start])


# ============================================================
# Exemple de rulare (afisate in aceeasi ordine ca in enunt)
# ============================================================

print("Paradigma Funcțională - Lucrarea de laborator 2 (Probleme de șah)")
print(f"Tabla: {N} x {N}")


def afiseaza_plasari(plasari, figura):
    if len(plasari) == 0:
        return
    print(deseneaza_plasare(plasari[0], figura))
    print()
    afiseaza_plasari(plasari[1:], figura)


def afiseaza(titlu, plasari, figura, cate):
    print()
    print(titlu)
    print("   Numărul maxim de figuri:  ", len(plasari[0]))
    print("   Numărul de plasări găsite:", len(plasari))
    print(f"   Primele {cate} plasări:")
    afiseaza_plasari(plasari[:cate], figura)


afiseaza("1. Nebuni — niciun nebun nu atacă alt nebun", nebuni(), "♗", 2)
afiseaza("2. Turnuri — niciun turn nu atacă alt turn", turnuri(), "♖", 2)
afiseaza("3. Cai — niciun cal nu atacă alt cal", cai(), "♘", 2)
afiseaza("4. Regine — nicio regină nu atacă altă regină", regine(), "♕", 2)

print()
print("5. Drumul calului — trece prin fiecare pătrățel o singură dată")
drum = drumul_calului((0, 0))
print("   Pornim din a8. Numărul din pătrățel = a câta mutare este.")


def simbol_drum(p):
    return drum.index(p) + 1


print(deseneaza(simbol_drum))
