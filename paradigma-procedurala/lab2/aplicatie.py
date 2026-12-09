# Lucrarea de laborator 2 - Paradigma procedurala
# Interactiunea cu o aplicatie externa prin API (Open-Meteo - vremea).
#
# Pornire:  python3 aplicatie.py
#
# Fisierul are doua parti:
#   1. procedurile care se executa cand apasam un buton
#   2. crearea ferestrei (campul pentru oras, butoanele, zonele de text)
# Procedurile care vorbesc cu API-ul sunt in fisierul api.py.
#
# Ce apare din Tkinter (biblioteca din Python pentru ferestre):
#   tk.Tk()                     fereastra programului
#   tk.Frame(...)               un rand in care punem butoane
#   tk.Button(..., command=p)   buton; cand il apasam se executa procedura p
#   tk.Label(...)               un text simplu
#   tk.Entry(...)               camp de o linie in care scrie utilizatorul
#   tk.Text(...)                zona mare de text
#   x.pack(...)                 aseaza elementul x in fereastra
#   zona.get("1.0", "end")      tot textul din zona ("1.0" = inceputul, "end" = sfarsitul)
#   messagebox.show...(a, b)    fereastra mica cu un mesaj
#   filedialog.ask...()         fereastra in care alegem un fisier
#   fereastra.mainloop()        porneste fereastra si asteapta apasarile de butoane

import tkinter as tk
from tkinter import filedialog, messagebox

import api


# ============================================================
# Proceduri pentru afisare
# ============================================================


# Sterge tot din zona de text si scrie textul nou
def scrie_in_zona(zona, text):
    zona.delete("1.0", "end")
    zona.insert("1.0", text)


# Arata in fereastra tot ce am trimis si am primit pana acum
def afiseaza_jurnalul():
    text = ""
    for linie in api.jurnal:
        text = text + linie + "\n"
    scrie_in_zona(zona_jurnal, text)
    zona_jurnal.see("end")


# Arata rezultatul unei operatii (None inseamna ca nu am primit datele)
def afiseaza_rezultatul(text):
    if text == None:
        messagebox.showerror("API", "Nu am primit datele de la server.")
    else:
        scrie_in_zona(zona_rezultat, text)
    afiseaza_jurnalul()


# ============================================================
# a. Conectare
# ============================================================


def actiune_conectare():
    if api.este_conectat():
        messagebox.showinfo("Conectare", "Suntem deja conectați.")
        return
    if not api.conecteaza():
        messagebox.showerror("Conectare", "Nu ne putem conecta. Verifică internetul.")
    afiseaza_jurnalul()


# ============================================================
# a + b + d. Trimitem cererea si citim raspunsul (operatiile 1 - 4)
# ============================================================


# Transmite catre API numele orasului scris de utilizator si primeste datele lui.
# Intoarce orasul gasit sau None daca nu putem continua.
def ia_orasul():
    if not api.este_conectat():
        messagebox.showwarning("API", "Mai întâi apasă «a. Conectare».")
        return None
    nume = camp_oras.get().strip()  # strip() taie spatiile de la margini
    if nume == "":
        messagebox.showwarning("API", "Scrie numele unui oraș.")
        return None
    oras = api.cauta_oras(nume)
    if oras == None:
        afiseaza_jurnalul()
        messagebox.showerror("API", "Orașul nu a fost găsit.")
    return oras


def operatia_1():
    oras = ia_orasul()
    if oras != None:
        afiseaza_rezultatul(api.vremea_acum(oras))


def operatia_2():
    oras = ia_orasul()
    if oras != None:
        afiseaza_rezultatul(api.prognoza_pe_zile(oras))


def operatia_3():
    oras = ia_orasul()
    if oras != None:
        afiseaza_rezultatul(api.prognoza_pe_ore(oras))


def operatia_4():
    oras = ia_orasul()
    if oras != None:
        afiseaza_rezultatul(api.calitatea_aerului(oras))


# ============================================================
# c. Salvare + Deschidere
# ============================================================
# Fereastra de alegere a fisierului intoarce un text gol
# daca utilizatorul a apasat "Cancel".


def actiune_salvare():
    text = zona_rezultat.get("1.0", "end").strip()
    if text == "":
        messagebox.showwarning("Salvare", "Încă nu am primit nimic de la API.")
        return
    cale = filedialog.asksaveasfilename(defaultextension=".txt", initialfile="vremea.txt")
    if len(cale) == 0:
        return
    api.salveaza_text(cale, text)
    messagebox.showinfo("Salvare", "Datele au fost salvate în:\n" + cale)


def actiune_deschidere():
    cale = filedialog.askopenfilename()
    if len(cale) == 0:
        return
    scrie_in_zona(zona_rezultat, api.deschide_text(cale))


# ============================================================
# e. Inchiderea conexiunii (aplicatia noastra ramane deschisa)
# ============================================================


def actiune_deconectare():
    if not api.este_conectat():
        messagebox.showinfo("Deconectare", "Nu suntem conectați.")
        return
    api.deconecteaza()
    afiseaza_jurnalul()


# ============================================================
# Crearea ferestrei (programul principal)
# ============================================================
# pack() aseaza elementul in fereastra; side="left" = unul langa altul.
# command=... spune ce procedura se executa cand apasam butonul.

fereastra = tk.Tk()
fereastra.title("Lucrarea 2 - API Open-Meteo (vremea)")
fereastra.geometry("900x700")

# Randul 1: conectare / deconectare (a, e) si salvare / deschidere (c)
rand1 = tk.Frame(fereastra)
rand1.pack(fill="x", padx=6, pady=4)
tk.Button(rand1, text="a. Conectare", command=actiune_conectare).pack(side="left")
tk.Button(rand1, text="e. Deconectare", command=actiune_deconectare).pack(side="left")
tk.Button(rand1, text="c. Salvează", command=actiune_salvare).pack(side="left")
tk.Button(rand1, text="c. Deschide", command=actiune_deschidere).pack(side="left")

# Randul 2: orasul si operatiile (d)
rand2 = tk.Frame(fereastra)
rand2.pack(fill="x", padx=6, pady=4)
tk.Label(rand2, text="Orașul:").pack(side="left")
camp_oras = tk.Entry(rand2, width=18)
camp_oras.insert(0, "Bălți")
camp_oras.pack(side="left")
tk.Button(rand2, text="1. Vremea acum", command=operatia_1).pack(side="left")
tk.Button(rand2, text="2. Prognoza 7 zile", command=operatia_2).pack(side="left")
tk.Button(rand2, text="3. Prognoza pe ore", command=operatia_3).pack(side="left")
tk.Button(rand2, text="4. Calitatea aerului", command=operatia_4).pack(side="left")

# Rezultatul operatiei
# Culorile le dam explicit, ca textul sa se vada si in tema intunecata (Dark Mode)
tk.Label(fereastra, text="Rezultatul:", anchor="w").pack(fill="x", padx=6)
zona_rezultat = tk.Text(fereastra, height=20, background="white", foreground="black")
zona_rezultat.pack(fill="both", expand=True, padx=6)

# Jurnalul comunicarii cu serverul
tk.Label(fereastra, text="Jurnal (ce trimitem și ce primim):", anchor="w").pack(fill="x", padx=6)
zona_jurnal = tk.Text(fereastra, height=8, background="#f4f4f4", foreground="black")
zona_jurnal.pack(fill="x", padx=6, pady=6)

fereastra.mainloop()
