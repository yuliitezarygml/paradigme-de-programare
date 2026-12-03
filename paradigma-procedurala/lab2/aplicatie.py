# Lucrarea de laborator 2 - Paradigma procedurala
# Interactiunea cu o aplicatie externa prin API (Open-Meteo - vremea).
#
# Pornire:  python3 aplicatie.py

import tkinter as tk
from tkinter import filedialog, messagebox

import api

# Variabile globale ale programului
fereastra = None
camp_oras = None
eticheta_stare = None
zona_rezultat = None
zona_jurnal = None

date_primite = {}        # tot ce am primit de la API despre orasul curent


# ============================================================
# Proceduri pentru afisare
# ============================================================

def scrie_in_zona(zona, text):
    zona.config(state="normal")
    zona.delete("1.0", "end")
    zona.insert("1.0", text)
    zona.config(state="disabled")


def afiseaza_jurnalul():
    scrie_in_zona(zona_jurnal, "\n".join(api.jurnal))
    zona_jurnal.see("end")


def afiseaza_starea():
    if api.este_conectat():
        eticheta_stare.config(text="● Conectat la Open-Meteo", fg="green")
    else:
        eticheta_stare.config(text="● Deconectat", fg="red")


def adauga_dictionar(linii, titlu, dictionar):
    linii.append(titlu)
    for cheie in dictionar:
        linii.append("   %s: %s" % (cheie, dictionar[cheie]))
    linii.append("")


def adauga_lista(linii, titlu, lista):
    linii.append(titlu)
    for element in lista:
        linii.append("   " + element)
    linii.append("")


# Afiseaza tot ce am primit despre oras (din date_primite).
def afiseaza_datele():
    linii = []
    if "oras" in date_primite:
        o = date_primite["oras"]
        linii.append("Orașul: %s, %s  (lat %s, lon %s)" % (
            o["nume"], o["tara"], o["latitudine"], o["longitudine"]))
        linii.append("")
    if "vremea_acum" in date_primite:
        adauga_dictionar(linii, "1. Vremea acum", date_primite["vremea_acum"])
    if "prognoza_zile" in date_primite:
        adauga_lista(linii, "2. Prognoza pe 7 zile", date_primite["prognoza_zile"])
    if "prognoza_ore" in date_primite:
        adauga_lista(linii, "3. Prognoza pe 24 de ore", date_primite["prognoza_ore"])
    if "aer" in date_primite:
        adauga_dictionar(linii, "4. Calitatea aerului", date_primite["aer"])
    scrie_in_zona(zona_rezultat, "\n".join(linii))


# ============================================================
# a. Conectare
# ============================================================

def actiune_conectare():
    if api.este_conectat():
        messagebox.showinfo("Conectare", "Suntem deja conectați.")
        return
    try:
        api.conecteaza()
    except OSError as eroare:
        api.deconecteaza()
        messagebox.showerror("Conectare", "Nu ne putem conecta: %s\nVerifică internetul." % eroare)
    afiseaza_starea()
    afiseaza_jurnalul()


# Verifica daca putem trimite o cerere.
def poate_trimite():
    if not api.este_conectat():
        messagebox.showwarning("API", "Mai întâi apasă «a. Conectare».")
        return False
    if camp_oras.get().strip() == "":
        messagebox.showwarning("API", "Scrie numele unui oraș.")
        return False
    return True


# Transmitem numele orasului catre API si primim coordonatele lui.
# Daca utilizatorul a scris alt oras, uitam datele vechi.
def ia_orasul():
    global date_primite
    nume = camp_oras.get().strip()
    if date_primite.get("cautat") != nume:
        date_primite = {"cautat": nume, "oras": api.cauta_oras(nume)}
    return date_primite["oras"]


# ============================================================
# a + b + d. Trimitem cererea, citim raspunsul (operatiile 1 - 4)
# ============================================================

def executa(operatie):
    if not poate_trimite():
        return
    try:
        oras = ia_orasul()
        if operatie == 1:
            date_primite["vremea_acum"] = api.vremea_acum(oras)
        elif operatie == 2:
            date_primite["prognoza_zile"] = api.prognoza_pe_zile(oras)
        elif operatie == 3:
            date_primite["prognoza_ore"] = api.prognoza_pe_ore(oras)
        elif operatie == 4:
            date_primite["aer"] = api.calitatea_aerului(oras)
    except (ValueError, OSError) as eroare:
        messagebox.showerror("API", str(eroare))
    afiseaza_datele()
    afiseaza_jurnalul()


def operatia_1():
    executa(1)

def operatia_2():
    executa(2)

def operatia_3():
    executa(3)

def operatia_4():
    executa(4)


# ============================================================
# c. Salvare + Deschidere
# ============================================================

def actiune_salvare():
    if len(date_primite) <= 2:
        messagebox.showwarning("Salvare", "Încă nu am primit vremea de la API.")
        return
    cale = filedialog.asksaveasfilename(
        defaultextension=".json",
        initialfile="vremea_" + date_primite["oras"]["nume"] + ".json",
        filetypes=[("Fișiere JSON", "*.json")])
    if cale == "":
        return
    api.salveaza_date(cale, date_primite)
    messagebox.showinfo("Salvare", "Datele au fost salvate în:\n" + cale)


def actiune_deschidere():
    global date_primite
    cale = filedialog.askopenfilename(filetypes=[("Fișiere JSON", "*.json")])
    if cale == "":
        return
    date_primite = api.deschide_date(cale)
    camp_oras.delete(0, "end")
    camp_oras.insert(0, date_primite.get("cautat", ""))
    afiseaza_datele()


# ============================================================
# e. Inchiderea conexiunii (aplicatia noastra ramane deschisa)
# ============================================================

def actiune_deconectare():
    if not api.este_conectat():
        messagebox.showinfo("Deconectare", "Nu suntem conectați.")
        return
    api.deconecteaza()
    afiseaza_starea()
    afiseaza_jurnalul()


# ============================================================
# Crearea ferestrei
# ============================================================

def adauga_butoane(parinte, butoane):
    for text, comanda in butoane:
        tk.Button(parinte, text=text, command=comanda).pack(side="left", padx=2)


def creeaza_fereastra():
    global fereastra, camp_oras, eticheta_stare, zona_rezultat, zona_jurnal

    fereastra = tk.Tk()
    fereastra.title("Lucrarea 2 — API Open-Meteo (vremea)")
    fereastra.geometry("950x700")

    # Randul 1: conectare / deconectare (a, e)
    rand1 = tk.Frame(fereastra)
    rand1.pack(fill="x", padx=6, pady=4)
    adauga_butoane(rand1, [("a. Conectare", actiune_conectare),
                           ("e. Deconectare", actiune_deconectare)])
    eticheta_stare = tk.Label(rand1, font=("Arial", 13, "bold"))
    eticheta_stare.pack(side="left", padx=12)

    # Randul 2: orasul + operatiile (d)
    rand2 = tk.Frame(fereastra)
    rand2.pack(fill="x", padx=6, pady=4)
    tk.Label(rand2, text="Orașul:").pack(side="left")
    camp_oras = tk.Entry(rand2, width=18)
    camp_oras.insert(0, "Bălți")
    camp_oras.pack(side="left", padx=4)
    adauga_butoane(rand2, [("1. Vremea acum", operatia_1),
                           ("2. Prognoza 7 zile", operatia_2),
                           ("3. Prognoza pe ore", operatia_3),
                           ("4. Calitatea aerului", operatia_4)])

    # Randul 3: salvare / deschidere (c)
    rand3 = tk.Frame(fereastra)
    rand3.pack(fill="x", padx=6, pady=4)
    adauga_butoane(rand3, [("c. Salvează", actiune_salvare),
                           ("c. Deschide", actiune_deschidere)])

    # Jurnalul comunicarii cu serverul (jos)
    # Culorile le dam explicit, ca textul sa se vada si in tema intunecata (Dark Mode)
    zona_jurnal = tk.Text(fereastra, height=8, background="#f4f4f4", foreground="black",
                          font=("Menlo", 11), state="disabled")
    zona_jurnal.pack(side="bottom", fill="x", padx=6, pady=(0, 6))
    tk.Label(fereastra, text="Jurnal (ce trimitem și ce primim):", anchor="w").pack(
        side="bottom", fill="x", padx=6)

    # Rezultatul (mijloc)
    zona_rezultat = tk.Text(fereastra, wrap="word", font=("Menlo", 12), state="disabled",
                            background="white", foreground="black")
    zona_rezultat.pack(fill="both", expand=True, padx=6, pady=4)

    afiseaza_starea()


# ============================================================
# Programul principal
# ============================================================

def main():
    creeaza_fereastra()
    fereastra.mainloop()


if __name__ == "__main__":
    main()
