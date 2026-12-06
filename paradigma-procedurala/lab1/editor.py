# Lucrarea de laborator 1 - Paradigma procedurala
# Editor de text: deschide / salveaza un fisier si analizeaza textul (punctele a - f).
#
# Pornire:  python3 editor.py
#
# Cum este construit programul:
#   - sus sunt butoanele, la mijloc zona de scris, jos zona cu rezultate
#   - fiecare buton apeleaza una dintre procedurile de mai jos
#   - procedurile de calcul (hash, codificare, ...) sunt in fisierul proceduri.py

import tkinter as tk  # biblioteca pentru ferestre
from tkinter import filedialog  # ferestrele "Deschide" / "Salveaza"

from proceduri import *  # luam toate procedurile din proceduri.py

CHEIE = 3  # cu cate pozitii deplasam caracterele la codificare


# ============================================================
# Proceduri ajutatoare
# ============================================================


# Intoarce textul scris in editor
def ia_textul():
    return editor.get("1.0", "end-1c")


# Inlocuieste textul din editor cu altul
def pune_textul(text):
    editor.delete("1.0", "end")
    editor.insert("1.0", text)


# Scrie un text in zona de rezultate (jos)
def afiseaza_rezultat(text):
    rezultate.delete("1.0", "end")
    rezultate.insert("1.0", text)


# ============================================================
# Deschiderea si salvarea fisierului
# ============================================================


def deschide_fisier():
    cale = filedialog.askopenfilename()  # utilizatorul alege fisierul
    if len(cale) == 0:  # a apasat "Cancel"
        return
    f = open(cale, "r", encoding="utf-8")
    pune_textul(f.read())
    f.close()


def salveaza_fisier():
    cale = filedialog.asksaveasfilename(defaultextension=".txt")
    if len(cale) == 0:
        return
    f = open(cale, "w", encoding="utf-8")
    f.write(ia_textul())
    f.close()


# ============================================================
# Butoanele a - f
# ============================================================


# a. Cel mai frecvent cuvant si cea mai frecventa expresie (din doua cuvinte)
def actiune_cel_mai_frecvent():
    text = ia_textul()
    cuvant, aparitii_cuvant = gaseste_cel_mai_frecvent(text, 1)
    expresie, aparitii_expresie = gaseste_cel_mai_frecvent(text, 2)
    rezultat = "a. Cel mai frecvent cuvânt / expresie\n"
    rezultat = rezultat + "Cuvântul: " + cuvant + " - apare de " + str(aparitii_cuvant) + " ori\n"
    rezultat = rezultat + "Expresia: " + expresie + " - apare de " + str(aparitii_expresie) + " ori\n"
    afiseaza_rezultat(rezultat)


# b. Hash-ul textului
def actiune_hash():
    rezultat = "b. Hash-ul textului\n"
    rezultat = rezultat + "Suma codurilor ASCII: " + str(hash_text(ia_textul())) + "\n"
    afiseaza_rezultat(rezultat)


# c. Codifica textul din editor si verifica daca se decodifica corect
def actiune_codifica():
    original = ia_textul()
    codificat = codifica_text(original, CHEIE)
    pune_textul(codificat)
    rezultat = "c. Textul a fost codificat (cheia = " + str(CHEIE) + ")\n"
    if decodifica_text(codificat, CHEIE) == original:
        rezultat = rezultat + "Verificare: textul decodificat coincide cu originalul\n"
    else:
        rezultat = rezultat + "Verificare: EROARE, textul decodificat diferă de original\n"
    afiseaza_rezultat(rezultat)


# c. Decodifica textul din editor
def actiune_decodifica():
    pune_textul(decodifica_text(ia_textul(), CHEIE))
    afiseaza_rezultat("c. Textul a fost decodificat (cheia = " + str(CHEIE) + ")\n")


# d. Analiza propozitiilor
def actiune_propozitii():
    propozitii = imparte_in_propozitii(ia_textul())
    medie = round(lungime_medie_propozitii(propozitii), 2)  # 2 cifre dupa virgula
    rezultat = "d. Analiza propozițiilor\n"
    rezultat = rezultat + "Numărul de propoziții: " + str(len(propozitii)) + "\n"
    rezultat = rezultat + "Lungimea medie: " + str(medie) + " cuvinte\n"
    rezultat = rezultat + "Propoziția cea mai lungă: " + propozitia_cea_mai_lunga(propozitii) + "\n"
    rezultat = rezultat + "Propozițiile:\n"
    for p in propozitii:
        rezultat = rezultat + "  - " + p + "\n"
    afiseaza_rezultat(rezultat)


# e. Statistica textuala
def actiune_statistica():
    text = ia_textul()
    rezultat = "e. Statistică textuală\n"
    rezultat = rezultat + "Numărul total de cuvinte: " + str(numar_cuvinte(text)) + "\n"
    rezultat = rezultat + "Numărul de caractere: " + str(numar_caractere(text)) + "\n"
    rezultat = rezultat + "Numărul de linii: " + str(numar_linii(text)) + "\n"
    rezultat = rezultat + "Numărul de cuvinte unice: " + str(numar_cuvinte_unice(text)) + "\n"
    afiseaza_rezultat(rezultat)


# f. Sortarea liniilor si a propozitiilor dupa lungime (in caractere)
def actiune_sortare():
    text = ia_textul()
    rezultat = "f. Sortarea după lungime\n"
    rezultat = rezultat + "Liniile, de la cea mai scurtă la cea mai lungă:\n"
    for linie in sorteaza_dupa_lungime(imparte_in_linii(text)):
        rezultat = rezultat + "  (" + str(len(linie)) + ") " + linie + "\n"
    rezultat = rezultat + "Propozițiile, de la cea mai scurtă la cea mai lungă:\n"
    for p in sorteaza_dupa_lungime(imparte_in_propozitii(text)):
        rezultat = rezultat + "  (" + str(len(p)) + ") " + p + "\n"
    afiseaza_rezultat(rezultat)


# ============================================================
# Programul principal: construim fereastra
# ============================================================

fereastra = tk.Tk()
fereastra.title("Editor de text")
fereastra.geometry("900x650")

# Randul cu butoane (sus).
# text = ce scrie pe buton, command = procedura apelata cand apasam butonul.
bara = tk.Frame(fereastra)
bara.pack(side="top", fill="x")
tk.Button(bara, text="Deschide", command=deschide_fisier).pack(side="left")
tk.Button(bara, text="Salvează", command=salveaza_fisier).pack(side="left")
tk.Button(bara, text="a. Frecvent", command=actiune_cel_mai_frecvent).pack(side="left")
tk.Button(bara, text="b. Hash", command=actiune_hash).pack(side="left")
tk.Button(bara, text="c. Codifică", command=actiune_codifica).pack(side="left")
tk.Button(bara, text="c. Decodifică", command=actiune_decodifica).pack(side="left")
tk.Button(bara, text="d. Propoziții", command=actiune_propozitii).pack(side="left")
tk.Button(bara, text="e. Statistică", command=actiune_statistica).pack(side="left")
tk.Button(bara, text="f. Sortare", command=actiune_sortare).pack(side="left")

# Zona cu rezultate (jos)
rezultate = tk.Text(fereastra, height=12)
rezultate.pack(side="bottom", fill="x")

# Zona de scris (la mijloc)
editor = tk.Text(fereastra)
editor.pack(side="top", fill="both", expand=True)

# Pornim fereastra: programul asteapta sa apasam butoanele
fereastra.mainloop()
