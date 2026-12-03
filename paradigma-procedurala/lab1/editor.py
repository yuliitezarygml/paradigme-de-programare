# Lucrarea de laborator 1 - Paradigma procedurala
# Editor de text cu posibilitatea de a deschide / salva fisiere
# si cu procedurile de analiza a textului (punctele a - f).
#
# Pornire:  python3 editor.py

import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

from proceduri import (
    gaseste_cel_mai_frecvent, numara_expresie,
    hash_text, hash_suma_ascii,
    codifica_text, decodifica_text,
    imparte_in_propozitii, lungime_medie_propozitii, propozitia_cea_mai_lunga,
    numar_cuvinte, numar_caractere, numar_caractere_fara_spatii,
    numar_linii, numar_cuvinte_unice,
    imparte_in_linii, sorteaza_dupa_lungime,
)

# Variabile globale ale programului (le creeaza procedura creeaza_fereastra)
fereastra = None
editor = None
rezultate = None
bara_stare = None
fisier_curent = None     # calea fisierului deschis (None = fisier nou)


# ============================================================
# Proceduri pentru editor
# ============================================================

def ia_textul():
    return editor.get("1.0", "end-1c")


def pune_textul(text):
    editor.delete("1.0", "end")
    editor.insert("1.0", text)


def afiseaza_rezultat(titlu, linii):
    rezultate.config(state="normal")
    rezultate.delete("1.0", "end")
    rezultate.insert("end", titlu + "\n")
    rezultate.insert("end", "-" * len(titlu) + "\n")
    for linie in linii:
        rezultate.insert("end", linie + "\n")
    rezultate.config(state="disabled")


def aparitii_text(numar):
    if numar == 1:
        return "1 apariție"
    return "%d apariții" % numar


def actualizeaza_titlul():
    if fisier_curent is None:
        nume = "Fișier nou"
    else:
        nume = fisier_curent
    fereastra.title("Editor de text — " + nume)
    bara_stare.config(text=nume)


# ============================================================
# Meniul "Fișier": nou / deschide / salvează
# ============================================================

def fisier_nou():
    global fisier_curent
    pune_textul("")
    fisier_curent = None
    actualizeaza_titlul()


def deschide_fisier():
    global fisier_curent
    cale = filedialog.askopenfilename(
        filetypes=[("Fișiere text", "*.txt"), ("Toate fișierele", "*.*")])
    if cale == "":
        return
    f = open(cale, "r", encoding="utf-8")
    pune_textul(f.read())
    f.close()
    fisier_curent = cale
    actualizeaza_titlul()


def salveaza_in(cale):
    f = open(cale, "w", encoding="utf-8")
    f.write(ia_textul())
    f.close()


def salveaza_ca():
    global fisier_curent
    cale = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Fișiere text", "*.txt"), ("Toate fișierele", "*.*")])
    if cale == "":
        return
    salveaza_in(cale)
    fisier_curent = cale
    actualizeaza_titlul()


def salveaza_fisier():
    if fisier_curent is None:
        salveaza_ca()
    else:
        salveaza_in(fisier_curent)
        messagebox.showinfo("Salvare", "Fișierul a fost salvat.")


# ============================================================
# Meniul "Analiză": punctele a - f
# ============================================================

# a. Cel mai frecvent cuvant si cea mai frecventa expresie
def actiune_cel_mai_frecvent():
    text = ia_textul()
    linii = []
    for lungime in [1, 2, 3]:
        expresie, aparitii = gaseste_cel_mai_frecvent(text, lungime)
        if lungime == 1:
            eticheta = "Cuvântul cel mai frecvent"
        else:
            eticheta = "Expresia cea mai frecventă (%d cuvinte)" % lungime
        if aparitii == 0:
            linii.append(eticheta + ": —")
        else:
            linii.append('%s: "%s" — %s' % (eticheta, expresie, aparitii_text(aparitii)))
    afiseaza_rezultat("a. Cel mai frecvent cuvânt / expresie", linii)


# a. Cautarea unui cuvant sau a unei expresii scrise de utilizator
def actiune_cauta_expresie():
    expresie = simpledialog.askstring("Căutare", "Scrie un cuvânt sau o expresie:")
    if expresie is None or expresie.strip() == "":
        return
    aparitii = numara_expresie(ia_textul(), expresie)
    afiseaza_rezultat("a. Căutare", ['"%s": %s' % (expresie.strip(), aparitii_text(aparitii))])


# b. Hash-ul textului
def actiune_hash():
    text = ia_textul()
    afiseaza_rezultat("b. Hash-ul textului", [
        "DJB2:                 %d" % hash_text(text),
        "Suma codurilor ASCII: %d" % hash_suma_ascii(text),
    ])


# c. Codificarea textului din editor
def actiune_codifica():
    cheie = simpledialog.askinteger("Codificare", "Cheia (deplasarea):", initialvalue=3)
    if cheie is None:
        return
    original = ia_textul()
    codificat = codifica_text(original, cheie)
    decodificat = decodifica_text(codificat, cheie)
    pune_textul(codificat)
    if decodificat == original:
        verificare = "textul decodificat coincide cu originalul ✔"
    else:
        verificare = "EROARE: textul decodificat diferă de original ✘"
    afiseaza_rezultat("c. Codificare (cheia = %d)" % cheie, [
        "Textul din editor a fost codificat.",
        "Verificare: " + verificare,
        "Pentru a reveni: Analiză → Decodifică, cu aceeași cheie.",
    ])


# c. Decodificarea textului din editor
def actiune_decodifica():
    cheie = simpledialog.askinteger("Decodificare", "Cheia (deplasarea):", initialvalue=3)
    if cheie is None:
        return
    pune_textul(decodifica_text(ia_textul(), cheie))
    afiseaza_rezultat("c. Decodificare (cheia = %d)" % cheie,
                      ["Textul din editor a fost decodificat."])


# d. Analiza propozitiilor
def actiune_propozitii():
    propozitii = imparte_in_propozitii(ia_textul())
    linii = ["Numărul de propoziții: %d" % len(propozitii),
             "Lungimea medie: %.2f cuvinte" % lungime_medie_propozitii(propozitii),
             "Propoziția cea mai lungă: " + propozitia_cea_mai_lunga(propozitii),
             "",
             "Propozițiile:"]
    numar = 1
    for p in propozitii:
        linii.append("  %d. %s" % (numar, p))
        numar = numar + 1
    afiseaza_rezultat("d. Analiza propozițiilor", linii)


# e. Statistica textuala
def actiune_statistica():
    text = ia_textul()
    afiseaza_rezultat("e. Statistică textuală", [
        "Numărul total de cuvinte:         %d" % numar_cuvinte(text),
        "Numărul de caractere:             %d" % numar_caractere(text),
        "Numărul de caractere fără spații: %d" % numar_caractere_fara_spatii(text),
        "Numărul de linii:                 %d" % numar_linii(text),
        "Numărul de cuvinte unice:         %d" % numar_cuvinte_unice(text),
    ])


# f. Sortarea liniilor si a propozitiilor dupa lungime
def actiune_sortare():
    text = ia_textul()
    linii = ["Liniile, de la cea mai scurtă la cea mai lungă:"]
    for linie in sorteaza_dupa_lungime(imparte_in_linii(text)):
        linii.append("  (%d) %s" % (len(linie), linie))
    linii.append("")
    linii.append("Propozițiile, de la cea mai scurtă la cea mai lungă:")
    for p in sorteaza_dupa_lungime(imparte_in_propozitii(text)):
        linii.append("  (%d) %s" % (len(p), p))
    afiseaza_rezultat("f. Sortarea după lungime (în caractere)", linii)


# ============================================================
# Crearea ferestrei
# ============================================================

def creeaza_meniul():
    meniu = tk.Menu(fereastra)

    meniu_fisier = tk.Menu(meniu, tearoff=0)
    meniu_fisier.add_command(label="Nou", command=fisier_nou)
    meniu_fisier.add_command(label="Deschide...", command=deschide_fisier)
    meniu_fisier.add_command(label="Salvează", command=salveaza_fisier)
    meniu_fisier.add_command(label="Salvează ca...", command=salveaza_ca)
    meniu_fisier.add_separator()
    meniu_fisier.add_command(label="Ieșire", command=fereastra.destroy)
    meniu.add_cascade(label="Fișier", menu=meniu_fisier)

    meniu_analiza = tk.Menu(meniu, tearoff=0)
    meniu_analiza.add_command(label="a. Cel mai frecvent cuvânt / expresie",
                              command=actiune_cel_mai_frecvent)
    meniu_analiza.add_command(label="a. Caută un cuvânt / o expresie...",
                              command=actiune_cauta_expresie)
    meniu_analiza.add_command(label="b. Hash-ul textului", command=actiune_hash)
    meniu_analiza.add_command(label="c. Codifică...", command=actiune_codifica)
    meniu_analiza.add_command(label="c. Decodifică...", command=actiune_decodifica)
    meniu_analiza.add_command(label="d. Analiza propozițiilor", command=actiune_propozitii)
    meniu_analiza.add_command(label="e. Statistică textuală", command=actiune_statistica)
    meniu_analiza.add_command(label="f. Sortarea după lungime", command=actiune_sortare)
    meniu.add_cascade(label="Analiză", menu=meniu_analiza)

    fereastra.config(menu=meniu)


def creeaza_butoanele():
    bara = tk.Frame(fereastra)
    bara.pack(side="top", fill="x", padx=4, pady=4)
    butoane = [
        ("Deschide", deschide_fisier),
        ("Salvează", salveaza_fisier),
        ("a. Frecvent", actiune_cel_mai_frecvent),
        ("a. Caută", actiune_cauta_expresie),
        ("b. Hash", actiune_hash),
        ("c. Codifică", actiune_codifica),
        ("c. Decodifică", actiune_decodifica),
        ("d. Propoziții", actiune_propozitii),
        ("e. Statistică", actiune_statistica),
        ("f. Sortare", actiune_sortare),
    ]
    for text, comanda in butoane:
        tk.Button(bara, text=text, command=comanda).pack(side="left", padx=2)


def creeaza_fereastra():
    global fereastra, editor, rezultate, bara_stare

    fereastra = tk.Tk()
    fereastra.geometry("900x650")

    creeaza_meniul()
    creeaza_butoanele()

    bara_stare = tk.Label(fereastra, anchor="w", relief="sunken")
    bara_stare.pack(side="bottom", fill="x")

    # Rezultatele analizei (jos, doar pentru citire)
    rezultate = tk.Text(fereastra, height=12, wrap="word",
                        background="#f4f4f4", foreground="black", state="disabled")
    rezultate.pack(side="bottom", fill="x", padx=4, pady=4)

    # Zona de editare (sus)
    editor = tk.Text(fereastra, wrap="word", undo=True, font=("Menlo", 13),
                     background="white", foreground="black", insertbackground="black")
    editor.pack(side="top", fill="both", expand=True, padx=4)

    actualizeaza_titlul()


# ============================================================
# Programul principal
# ============================================================

def main():
    creeaza_fereastra()
    fereastra.mainloop()


if __name__ == "__main__":
    main()
