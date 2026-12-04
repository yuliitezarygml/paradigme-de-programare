# Lucrarea de laborator 1 - Paradigma functionala (ecuatii)
#
# Reguli ale programarii functionale folosite aici:
#   - nu folosim bucle (for / while), in locul lor folosim RECURSIA
#   - nu modificam listele primite (fara .append()), mereu cream o lista noua cu +
#   - lucram doar cu functii simple si recursie (fara map, filter, lambda)


# ============================================================
# 1. Constructia listelor finite
# ============================================================
# Numerele naturale incep de la 0: 0, 1, 2, ..., N


# a. Lista patratelor numerelor naturale pana la N
#    patrate(4) -> [0, 1, 4, 9, 16]
#    Ideea: calculam lista pana la (N - 1) si adaugam la final N * N.
def patrate(N):
    if N < 0:
        return []
    if N == 0:
        return [0]
    return patrate(N - 1) + [N * N]


# Factorialul unui numar:
#    0! = 1
#    n! = n * (n - 1)!
def factorial(n):
    if n <= 0:
        return 1
    return n * factorial(n - 1)


# b. Lista factorialelor pana la N: [0!, 1!, 2!, ..., N!]
#    factoriale(4) -> [1, 1, 2, 6, 24]
#    Ideea: luam lista factorialelor pana la (N - 1) si adaugam factorial(N).
def factoriale(N):
    if N < 0:
        return []
    if N == 0:
        return [1]
    return factoriale(N - 1) + [factorial(N)]


# ============================================================
# 2. Functii de calcul al sirurilor
# ============================================================


# F(x, n) = x * n
# Inmultirea inseamna adunarea lui x de n ori:
#    F(x, 0) = 0
#    F(x, n) = x + F(x, n - 1)
def F1(x, n):
    if n <= 0:
        return 0
    return x + F1(x, n - 1)


# F(n) = 1 + 2 + ... + n
#    F(0) = 0
#    F(n) = n + F(n - 1)
def F2(n):
    if n <= 0:
        return 0
    return n + F2(n - 1)


# F(n) = suma de la j=1 la n din (suma de la i=1 la j din i)
# Suma din paranteza (1 + 2 + ... + j) este chiar F2(j).
# Deci: F3(n) = F2(1) + F2(2) + ... + F2(n)
def F3(n):
    if n <= 0:
        return 0
    return F2(n) + F3(n - 1)


# Construieste lista primilor n termeni pentru o functie f cu un parametru:
#    sir(F2, 5) -> [F2(1), F2(2), F2(3), F2(4), F2(5)] -> [1, 3, 6, 10, 15]
def sir(f, n):
    if n <= 0:
        return []
    return sir(f, n - 1) + [f(n)]


# F1 are doi parametri (x si n), asa ca pentru ea avem o functie separata:
#    sir_F1(3, 4) -> [3, 6, 9, 12]
def sir_F1(x, n):
    if n <= 0:
        return []
    return sir_F1(x, n - 1) + [F1(x, n)]


# ============================================================
# 3. Functii pentru lucrul cu liste
# ============================================================
# Cum luam elementele dintr-o lista fara bucle:
#   L[0]  -> primul element (de ex. pentru [5, 7, 9], L[0] este 5)
#   L[1:] -> restul listei fara primul element ([7, 9])
#   L[2:] -> restul listei fara primele doua elemente ([9])


# a. GetN(L, n) - al n-lea element din lista (numaram de la 1)
#    GetN([5, 7, 9], 2) -> 7
def GetN(L, n):
    if len(L) == 0 or n < 1:
        return None
    if n == 1:
        return L[0]
    return GetN(L[1:], n - 1)


# Functie ajutatoare pentru Set:
# Intoarce o lista noua din care am scos toate aparitiile elementului x.
#    scoate(4, [1, 4, 2, 4]) -> [1, 2]
def scoate(x, L):
    if len(L) == 0:
        return []
    if L[0] == x:
        return scoate(x, L[1:])
    return [L[0]] + scoate(x, L[1:])


# b. Set(L) - intoarce lista in care fiecare element apare o singura data
#    Set([4, 1, 4, 2, 1, 3]) -> [4, 1, 2, 3]
#    Ideea: pastram primul element, il scoatem din rest, apoi repetam pe rest.
def Set(L):
    if len(L) == 0:
        return []
    primul = L[0]
    rest = scoate(primul, L[1:])
    return [primul] + Set(rest)


# c. OddEven(L) - schimba intre ele elementele vecine (1 cu 2, 3 cu 4, ...)
#    OddEven([1, 2, 3, 4, 5]) -> [2, 1, 4, 3, 5]
def OddEven(L):
    if len(L) == 0:
        return []
    if len(L) == 1:
        return [L[0]]
    return [L[1], L[0]] + OddEven(L[2:])


# d. FuncList(L1, L2, F) - aplica functia F pe elementele de pe aceeasi pozitie
#    FuncList([1, 2, 3], [10, 20, 30], aduna) -> [11, 22, 33]
def FuncList(L1, L2, F):
    if len(L1) == 0 or len(L2) == 0:
        return []
    rezultat_pereche = F(L1[0], L2[0])
    restul = FuncList(L1[1:], L2[1:], F)
    return [rezultat_pereche] + restul


# Functii simple folosite ca argument F in FuncList
def aduna(a, b):
    return a + b


def inmulteste(a, b):
    return a * b


def maxim(a, b):
    if a > b:
        return a
    return b


# ============================================================
# Exemple de rulare
# ============================================================

print("Paradigma Funcțională - Lucrarea de laborator 1 (ecuații)")
print()

# ---------- 1 ----------
N = 5
print(f"1. Construcția listelor finite (N = {N})")
print("   a. Lista pătratelor numerelor naturale până la N:", patrate(N))
print("   b. Lista factorialelor până la N:", factoriale(N))
print()

# ---------- 2 ----------
x = 3
n = 6
print("2. Funcții de calcul al șirurilor")
print(f"   F1({x}, 4) = {F1(x, 4)}")
print(f"   Șirul F1 pentru x = {x}, n = 1..{n}:", sir_F1(x, n))
print(f"   F2(5) = {F2(5)}")
print(f"   Șirul F2 pentru n = 1..{n}:", sir(F2, n))
print(f"   F3(4) = {F3(4)}")
print(f"   Șirul F3 pentru n = 1..{n}:", sir(F3, n))
print()

# ---------- 3 ----------
L = [4, 1, 4, 2, 1, 3]
L1 = [1, 2, 3, 4]
L2 = [10, 20, 30, 40]

print("3. Funcții pentru lucrul cu liste")
print("   L =", L)
print("   a. GetN(L, 3) =", GetN(L, 3))
print("   b. Set(L)     =", Set(L))
print("   c. OddEven(L) =", OddEven(L))
print()
print("   L1 =", L1, "  L2 =", L2)
print("   d. FuncList(L1, L2, aduna)      =", FuncList(L1, L2, aduna))
print("   d. FuncList(L1, L2, inmulteste) =", FuncList(L1, L2, inmulteste))
print("   d. FuncList(L1, L2, maxim)      =", FuncList(L1, L2, maxim))
print(
    "   d. Liste de lungimi diferite:",
    FuncList([1, 2, 3], [10, 20], aduna),
)
