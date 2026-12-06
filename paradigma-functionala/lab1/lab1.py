# Lucrarea de laborator 1 - Paradigma functionala (ecuatii)
#
# Regula principala: NU folosim bucle (for / while).
# In locul lor folosim RECURSIA: functia se apeleaza pe ea insasi
# cu o problema mai mica, pana ajunge la cazul cel mai simplu.
#
# Tot ce trebuie sa stii din Python pentru acest fisier:
#   def nume(a, b):   definim o functie cu parametrii a si b
#   return valoare    functia intoarce rezultatul si se opreste
#   if conditie:      "daca" - randurile de sub el se executa doar cand conditia este adevarata
#   [1, 2, 3]         o lista
#   []                lista goala
#   L[0]              primul element din lista L
#   L[1:]             lista L fara primul element
#   [1, 2] + [3]      lipim doua liste -> [1, 2, 3]
#   x in L            adevarat daca x se gaseste in lista L
#   None              "nimic" (nu exista rezultat)


# ============================================================
# 1. Constructia listelor finite
# ============================================================


# a. Lista patratelor numerelor naturale pana la N
#    patrate(3) -> [0, 1, 4, 9]
#
#    Cum lucreaza, pas cu pas:
#       patrate(3) = patrate(2) + [9]
#       patrate(2) = patrate(1) + [4]
#       patrate(1) = patrate(0) + [1]
#       patrate(0) = [0]               <- aici recursia se opreste
#    Rezultat: [0] + [1] + [4] + [9] = [0, 1, 4, 9]
def patrate(N):
    if N <= 0:
        return [0]
    return patrate(N - 1) + [N * N]


# Factorialul unui numar:
#    0! = 1
#    n! = n * (n - 1)!
#    factorial(4) -> 4 * 3 * 2 * 1 = 24
def factorial(n):
    if n <= 0:
        return 1
    return n * factorial(n - 1)


# b. Lista factorialelor pana la N
#    factoriale(4) -> [1, 1, 2, 6, 24]
#    La fel ca la patrate: lista pana la (N - 1), plus factorialul lui N.
def factoriale(N):
    if N <= 0:
        return [1]
    return factoriale(N - 1) + [factorial(N)]


# ============================================================
# 2. Functii de calcul al sirurilor
# ============================================================


# F1(x, n) = x * n
# Inmultirea este adunarea lui x de n ori:
#    F1(x, 0) = 0
#    F1(x, n) = x + F1(x, n - 1)
def F1(x, n):
    if n <= 0:
        return 0
    return x + F1(x, n - 1)


# F2(n) = 1 + 2 + ... + n
#    F2(0) = 0
#    F2(n) = n + F2(n - 1)
def F2(n):
    if n <= 0:
        return 0
    return n + F2(n - 1)


# F3(n) = F2(1) + F2(2) + ... + F2(n)
# (suma de la j=1 la n din suma de la i=1 la j din i)
#    F3(0) = 0
#    F3(n) = F2(n) + F3(n - 1)
def F3(n):
    if n <= 0:
        return 0
    return F2(n) + F3(n - 1)


# ============================================================
# 3. Functii pentru lucrul cu liste
# ============================================================
# In toate functiile de mai jos ideea este aceeasi:
#   - daca lista este goala, ne oprim
#   - altfel lucram cu primul element L[0] si repetam pe restul listei L[1:]


# a. GetN(L, n) - al n-lea element din lista (numaram de la 1)
#    GetN([5, 7, 9], 2) -> 7
#    Ideea: aruncam primul element si cautam elementul (n - 1) in rest.
def GetN(L, n):
    if L == []:
        return None
    if n == 1:
        return L[0]
    return GetN(L[1:], n - 1)


# b. Set(L) - lista in care fiecare element apare o singura data
#    Set([4, 1, 4, 2, 1, 3]) -> [4, 2, 1, 3]
#    Ideea: daca primul element mai apare o data in rest, il sarim
#    (il vom lua mai tarziu). Daca nu mai apare, il pastram.
def Set(L):
    if L == []:
        return []
    if L[0] in L[1:]:
        return Set(L[1:])
    return [L[0]] + Set(L[1:])


# c. OddEven(L) - schimba intre ele elementele vecine (1 cu 2, 3 cu 4, ...)
#    OddEven([1, 2, 3, 4, 5]) -> [2, 1, 4, 3, 5]
#    Ideea: luam primele doua elemente, le punem invers, repetam pe rest.
def OddEven(L):
    if len(L) < 2:
        return L
    return [L[1], L[0]] + OddEven(L[2:])


# d. FuncList(L1, L2, F) - aplica functia F pe elementele de pe aceeasi pozitie
#    FuncList([1, 2, 3], [10, 20, 30], aduna) -> [11, 22, 33]
#    F este o functie cu doi parametri (de exemplu "aduna" de mai jos).
def FuncList(L1, L2, F):
    if L1 == [] or L2 == []:
        return []
    return [F(L1[0], L2[0])] + FuncList(L1[1:], L2[1:], F)


# Functii simple pe care le dam ca F in FuncList
def aduna(a, b):
    return a + b


def inmulteste(a, b):
    return a * b


# ============================================================
# Exemple de rulare
# ============================================================

print("Paradigma Funcțională - Lucrarea de laborator 1 (ecuații)")
print()

print("1. Construcția listelor finite")
print("   a. patrate(5)    =", patrate(5))
print("   b. factoriale(5) =", factoriale(5))
print()

print("2. Funcții de calcul al șirurilor")
print("   F1(3, 4) =", F1(3, 4))
print("   F2(5)    =", F2(5))
print("   F3(4)    =", F3(4))
print("   Primii termeni F1(3, n):", F1(3, 1), F1(3, 2), F1(3, 3), F1(3, 4))
print("   Primii termeni F2(n):   ", F2(1), F2(2), F2(3), F2(4))
print("   Primii termeni F3(n):   ", F3(1), F3(2), F3(3), F3(4))
print()

L = [4, 1, 4, 2, 1, 3]
L1 = [1, 2, 3, 4]
L2 = [10, 20, 30, 40]

print("3. Funcții pentru lucrul cu liste")
print("   L =", L)
print("   a. GetN(L, 3) =", GetN(L, 3))
print("   b. Set(L)     =", Set(L))
print("   c. OddEven(L) =", OddEven(L))
print()
print("   L1 =", L1)
print("   L2 =", L2)
print("   d. FuncList(L1, L2, aduna)      =", FuncList(L1, L2, aduna))
print("   d. FuncList(L1, L2, inmulteste) =", FuncList(L1, L2, inmulteste))
