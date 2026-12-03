# Lucrarea de laborator 1 - Paradigma functionala (ecuatii)
#
# Reguli ale programarii functionale folosite aici:
#   - nu folosim bucle for / while, in locul lor folosim RECURSIA
#   - nu modificam listele primite, mereu cream o lista noua
#   - folosim functiile map, filter si lambda


# ============================================================
# 1. Constructia listelor finite
# ============================================================

# Numerele naturale: 0, 1, 2, ..., N  (in matematica din Moldova 0 este natural)

# a. Lista patratelor numerelor naturale pana la N
#    patrate(4) -> [0, 1, 4, 9, 16]
def patrate(N):
    return list(map(lambda x: x * x, range(0, N + 1)))


# Factorialul unui numar, scris recursiv:
#    0! = 1
#    n! = n * (n - 1)!
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# b. Lista factorialelor pana la N: [0!, 1!, 2!, ..., N!]
#    factoriale(4) -> [1, 1, 2, 6, 24]
def factoriale(N):
    return list(map(factorial, range(0, N + 1)))


# ============================================================
# 2. Functii de calcul al sirurilor
# ============================================================

# F(x, n) = x * n
# Inmultirea este adunarea lui x de n ori:
#    F(x, 0) = 0
#    F(x, n) = x + F(x, n - 1)
def F1(x, n):
    if n == 0:
        return 0
    return x + F1(x, n - 1)


# F(n) = 1 + 2 + ... + n
#    F(0) = 0
#    F(n) = n + F(n - 1)
def F2(n):
    if n == 0:
        return 0
    return n + F2(n - 1)


# F(n) = suma de la j=1 la n din (suma de la i=1 la j din i)
# Adica: F2(1) + F2(2) + ... + F2(n)
#    F(0) = 0
#    F(n) = F2(n) + F(n - 1)
def F3(n):
    if n == 0:
        return 0
    return F2(n) + F3(n - 1)


# Sirul (primii n termeni) dat de o functie f: [f(1), f(2), ..., f(n)]
#    sir(F2, 5) -> [1, 3, 6, 10, 15]
def sir(f, n):
    return list(map(f, range(1, n + 1)))


# ============================================================
# 3. Functii pentru lucrul cu liste
# ============================================================
# Notatie: L[0] este primul element (capul listei),
#          L[1:] este restul listei (coada listei).

# a. GetN(L, n) - al n-lea element din lista (numaram de la 1)
#    GetN([5, 7, 9], 2) -> 7
def GetN(L, n):
    if n == 1:
        return L[0]
    return GetN(L[1:], n - 1)


# b. Set(L) - fiecare element apare o singura data
#    Set([1, 2, 1, 3, 2]) -> [1, 2, 3]
#    Luam primul element, il scoatem din rest si repetam pentru rest.
def Set(L):
    if len(L) == 0:
        return []
    primul = L[0]
    restul_fara_primul = list(filter(lambda x: x != primul, L[1:]))
    return [primul] + Set(restul_fara_primul)


# c. OddEven(L) - schimba intre ele elementele vecine (1 cu 2, 3 cu 4, ...)
#    OddEven([1, 2, 3, 4, 5]) -> [2, 1, 4, 3, 5]
def OddEven(L):
    if len(L) < 2:
        return L
    return [L[1], L[0]] + OddEven(L[2:])


# d. FuncList(L1, L2, F) - aplica F pe elementele de pe aceeasi pozitie
#    FuncList([1, 2, 3], [10, 20, 30], lambda a, b: a + b) -> [11, 22, 33]
def FuncList(L1, L2, F):
    if len(L1) == 0 or len(L2) == 0:
        return []
    return [F(L1[0], L2[0])] + FuncList(L1[1:], L2[1:], F)


# ============================================================
# Exemple de rulare (titlurile sunt luate exact din enunt)
# ============================================================

print("Paradigma Funcțională")
print("Lucrarea de laborator 1 (ecuații)")
print()

# ---------- 1 ----------
N = 5
print("1. Construcția listelor finite   (N = %d)" % N)
print("   a. Lista pătratelor numerelor naturale până la N.")
print("      ", patrate(N))
print("   b. Lista factorialelor până la N.")
print("      ", factoriale(N))
print()

# ---------- 2 ----------
x = 3
n = 6
print("2. Funcții de calcul al șirurilor   (n = %d)" % n)
print()
print("      F(x, n) = x * n")
print()
print("      x = %d:  F(%d, 1..%d) =" % (x, x, n), sir(lambda k: F1(x, k), n))
print()
print("                {n}")
print("      F(n) =     Σ     i")
print("              {i=1}")
print()
print("      F(1..%d) =" % n, sir(F2, n))
print()
print("                {n}      j")
print("      F(n) =     Σ    (  Σ   i )")
print("              {j=1}     i=1")
print()
print("      F(1..%d) =" % n, sir(F3, n))
print()

# ---------- 3 ----------
L = [4, 1, 4, 2, 1, 3]
L1 = [1, 2, 3, 4]
L2 = [10, 20, 30, 40]
print("3. Funcții pentru lucrul cu șiruri/lista")
print("   L =", L)
print()
print("   a. GetN(L, n) — funcția de extragere a celui de-al n-lea element dintr-o listă dată.")
print("      GetN(L, 3) =", GetN(L, 3))
print()
print("   b. Set(L) — funcția care întoarce lista ce conține o singură apariție")
print("      pentru fiecare atom din lista dată.")
print("      Set(L) =", Set(L))
print()
print("   c. OddEven(L) — funcția care inversează între ele elementele pare și impare")
print("      vecine din lista dată.")
print("      OddEven(L) =", OddEven(L))
print()
print("   d. FuncList(L1, L2, F) — funcția care însumează atomii corespunzători după")
print("      poziție din listele L1 și L2, conform funcției F.")
print("      L1 =", L1, "  L2 =", L2)
print("      FuncList(L1, L2, +)   =", FuncList(L1, L2, lambda a, b: a + b))
print("      FuncList(L1, L2, *)   =", FuncList(L1, L2, lambda a, b: a * b))
print("      FuncList(L1, L2, max) =", FuncList(L1, L2, max))
print("      Liste de lungimi diferite: FuncList([1, 2, 3], [10, 20], +) =",
      FuncList([1, 2, 3], [10, 20], lambda a, b: a + b))
