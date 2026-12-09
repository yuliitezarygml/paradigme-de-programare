# Lucrarea de laborator 2 - Paradigma procedurala
# Procedurile care lucreaza cu API-ul extern de vreme Open-Meteo.
#
# Open-Meteo este un serviciu public si gratuit pentru prognoza meteo.
# Nu cere cheie sau inregistrare. Documentatie: https://open-meteo.com/en/docs
# Folosim trei API-uri ale lui: cautarea oraselor, vremea si calitatea aerului.
#
# Cum vorbim cu API-ul:
#   1. ne conectam la servere               -> conecteaza()
#   2. trimitem o cerere (ce vrem sa aflam) -> trimite_cerere()
#   3. citim raspunsul serverului           -> citeste_raspuns()
#   4. la final inchidem conexiunile        -> deconecteaza()
#
# Ce apare din Python in acest fisier:
#   import ...            luam proceduri gata facute din Python
#   def nume(a, b):       definim o procedura cu parametrii a si b
#   return valoare        procedura intoarce rezultatul si se opreste
#   if conditie:          "daca"
#   True, False           adevarat, fals
#   for x in lista:       repeta randurile de dedesubt pentru fiecare element
#   range(n)              numerele 0, 1, ..., n - 1
#   [1, 2, 3]             lista;  lista[0] este primul element
#   lista.append(x)       adauga x la sfarsitul listei
#   len(x)                cate elemente are x
#   {"a": 1, "b": 2}      dictionar: perechi nume -> valoare
#   d["a"]                valoarea cu numele "a" din dictionarul d
#   "a" in d              adevarat daca dictionarul d are numele "a"
#   d.clear()             goleste dictionarul d
#   "ab" + "cd"           lipim doua texte -> "abcd"
#   str(5)                transforma numarul in text: "5"
#   t.replace("T", " ")   inlocuieste in textul t litera T cu un spatiu
#   "\n"                  trecere la rand nou intr-un text
#   None                  "nimic" (nu exista rezultat)
#   try: ... except ...:  incercam ceva; daca apare o eroare, facem altceva

import http.client
import json
import os
import ssl
from urllib.parse import quote

# Open-Meteo are trei API-uri, fiecare pe serverul lui:
SERVERE = {
    "orase": "geocoding-api.open-meteo.com",    # cautarea oraselor (coordonate)
    "vreme": "api.open-meteo.com",              # vremea si prognoza
    "aer": "air-quality-api.open-meteo.com",    # calitatea aerului
}

# Fisierul cu certificatele sistemului macOS (vezi procedura conecteaza)
CERTIFICATE_MAC = "/etc/ssl/cert.pem"

conexiuni = {}   # conexiunile deschise: {"orase": ..., "vreme": ..., "aer": ...}
jurnal = []      # aici scriem tot ce trimitem si primim


# ============================================================
# a. Conectarea si transmiterea informatiei
# ============================================================


# Deschide cate o conexiune securizata (HTTPS) cu fiecare server.
# Intoarce True daca ne-am conectat si False daca nu (de exemplu, nu este internet).
# OSError = eroare de retea.
#
# Pentru HTTPS, Python verifica certificatul serverului. Python instalat de pe
# python.org pe Mac nu are certificatele lui, de aceea le adaugam pe cele ale
# sistemului macOS (daca fisierul exista). Fara ele conectarea esueaza.
def conecteaza():
    try:
        certificate = ssl.create_default_context()
        if os.path.exists(CERTIFICATE_MAC):
            certificate.load_verify_locations(CERTIFICATE_MAC)
        for nume in SERVERE:
            conexiune = http.client.HTTPSConnection(SERVERE[nume], timeout=15, context=certificate)
            conexiune.connect()
            conexiuni[nume] = conexiune
            jurnal.append("Conectat la " + SERVERE[nume])
        return True
    except OSError:
        deconecteaza()
        jurnal.append("Nu ne-am putut conecta.")
        return False


def este_conectat():
    return len(conexiuni) > 0


# Transmite cererea catre server. "cale" spune ce vrem sa aflam, de exemplu:
#    "/v1/search?count=10&name=Chisinau"
def trimite_cerere(server, cale):
    conexiuni[server].request("GET", cale)
    jurnal.append("→ Trimis:  " + SERVERE[server] + cale)


# ============================================================
# b. Citirea informatiei din aplicatia externa
# ============================================================


# Citeste raspunsul serverului. Codul 200 inseamna "totul e bine".
# Serverul raspunde in format JSON, iar json.loads il transforma in dictionar.
# Intoarce dictionarul primit sau None daca serverul a raspuns cu o eroare.
def citeste_raspuns(server):
    raspuns = conexiuni[server].getresponse()
    continut = raspuns.read()
    jurnal.append("← Primit:  codul " + str(raspuns.status) + ", " + str(len(continut)) + " octeți")
    if raspuns.status != 200:
        return None
    return json.loads(continut)


# Trimite cererea si citeste raspunsul. Intoarce datele primite sau None.
# Serverul inchide conexiunea daca nu trimitem nimic un timp. De aceea,
# daca apare o eroare de retea, inchidem conexiunea si mai incercam o data
# (request() deschide singur conexiunea din nou).
def cere(server, cale):
    for incercare in [1, 2]:
        try:
            trimite_cerere(server, cale)
            return citeste_raspuns(server)
        except OSError:
            jurnal.append("Conexiunea s-a întrerupt.")
            conexiuni[server].close()
    return None


# API-ul intoarce mai multe orase cu nume asemanator, cel mai mare primul
# (de exemplu pentru "Balti" primul este Baltimore din SUA).
# De aceea: daca in lista este un oras din Moldova ("MD"), il alegem pe el,
# altfel luam primul oras din lista.
def alege_orasul(orase):
    for oras in orase:
        if "country_code" in oras and oras["country_code"] == "MD":
            return oras
    return orase[0]


# Transmite numele orasului si primeste datele lui (nume, tara, coordonate).
# quote() pregateste numele pentru adresa: "Bălți" -> "B%C4%83l%C8%9Bi"
# Intoarce un dictionar sau None daca orasul nu a fost gasit.
#    cauta_oras("Chisinau") -> {"name": "Chișinău", "country": "Moldova",
#                               "latitude": 47.00902, "longitude": 28.85938, ...}
def cauta_oras(nume):
    jurnal.append("")
    jurnal.append("Căutăm orașul «" + nume + "»")
    date = cere("orase", "/v1/search?count=10&name=" + quote(nume))
    if date == None or "results" not in date:
        return None
    return alege_orasul(date["results"])


# Numele orasului impreuna cu tara:  "Chișinău, Moldova"
def nume_complet(oras):
    if "country" in oras:
        return oras["name"] + ", " + oras["country"]
    return oras["name"]


# Coordonatele orasului, scrise asa cum le cere API-ul:
#    "latitude=47.00902&longitude=28.85938"
def coordonate(oras):
    return "latitude=" + str(oras["latitude"]) + "&longitude=" + str(oras["longitude"])


# ============================================================
# d. Operatii prin API (fiecare este o procedura separata)
# ============================================================
# Fiecare operatie trimite o cerere, citeste raspunsul si intoarce
# un text gata de afisat (sau None daca nu am primit datele).


# Operatia 1: vremea in acest moment
def vremea_acum(oras):
    jurnal.append("Operația 1: vremea acum")
    cale = "/v1/forecast?" + coordonate(oras) + "&timezone=auto"
    cale = cale + "&current=temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m"
    date = cere("vreme", cale)
    if date == None:
        return None
    acum = date["current"]
    text = "1. Vremea acum în " + nume_complet(oras) + "\n\n"
    text = text + "Ora:          " + acum["time"].replace("T", " ") + "\n"
    text = text + "Temperatura:  " + str(acum["temperature_2m"]) + " °C\n"
    text = text + "Se simte ca:  " + str(acum["apparent_temperature"]) + " °C\n"
    text = text + "Umiditatea:   " + str(acum["relative_humidity_2m"]) + " %\n"
    text = text + "Vântul:       " + str(acum["wind_speed_10m"]) + " km/h\n"
    return text


# Operatia 2: prognoza pe 7 zile
# In raspuns fiecare marime este o lista cu 7 valori, cate una pentru fiecare zi.
def prognoza_pe_zile(oras):
    jurnal.append("Operația 2: prognoza pe 7 zile")
    cale = "/v1/forecast?" + coordonate(oras) + "&timezone=auto&forecast_days=7"
    cale = cale + "&daily=temperature_2m_min,temperature_2m_max,precipitation_sum"
    date = cere("vreme", cale)
    if date == None:
        return None
    zile = date["daily"]
    text = "2. Prognoza pe 7 zile în " + nume_complet(oras) + "\n\n"
    for i in range(len(zile["time"])):
        text = text + zile["time"][i] + ":  de la " + str(zile["temperature_2m_min"][i])
        text = text + " până la " + str(zile["temperature_2m_max"][i]) + " °C"
        text = text + ",  precipitații " + str(zile["precipitation_sum"][i]) + " mm\n"
    return text


# Operatia 3: prognoza pe ore pentru ziua de azi (24 de valori)
def prognoza_pe_ore(oras):
    jurnal.append("Operația 3: prognoza pe ore")
    cale = "/v1/forecast?" + coordonate(oras) + "&timezone=auto&forecast_days=1"
    cale = cale + "&hourly=temperature_2m,precipitation_probability"
    date = cere("vreme", cale)
    if date == None:
        return None
    ore = date["hourly"]
    text = "3. Prognoza pe ore pentru azi în " + nume_complet(oras) + "\n\n"
    for i in range(len(ore["time"])):
        text = text + ore["time"][i].replace("T", " ") + ":  " + str(ore["temperature_2m"][i]) + " °C"
        text = text + ",  șansă de precipitații " + str(ore["precipitation_probability"][i]) + " %\n"
    return text


# Operatia 4: calitatea aerului in acest moment (al treilea API)
# AQI = indicele european al calitatii aerului: cu cat e mai mic, cu atat aerul e mai curat.
def calitatea_aerului(oras):
    jurnal.append("Operația 4: calitatea aerului")
    cale = "/v1/air-quality?" + coordonate(oras) + "&timezone=auto"
    cale = cale + "&current=european_aqi,pm10,pm2_5"
    date = cere("aer", cale)
    if date == None:
        return None
    acum = date["current"]
    indice = acum["european_aqi"]
    text = "4. Calitatea aerului în " + nume_complet(oras) + "\n\n"
    text = text + "Ora:              " + acum["time"].replace("T", " ") + "\n"
    text = text + "Indicele AQI:     " + str(indice) + " - " + apreciaza_aerul(indice) + "\n"
    text = text + "Particule PM10:   " + str(acum["pm10"]) + " μg/m³\n"
    text = text + "Particule PM2.5:  " + str(acum["pm2_5"]) + " μg/m³\n"
    return text


# Spune in cuvinte cat de bun este aerul, dupa indicele AQI
#    apreciaza_aerul(35) -> "bun"
def apreciaza_aerul(indice):
    if indice == None:
        return "necunoscut"
    if indice <= 20:
        return "foarte bun"
    if indice <= 40:
        return "bun"
    if indice <= 60:
        return "mediu"
    if indice <= 80:
        return "slab"
    return "foarte slab"


# ============================================================
# c. Salvarea si deschiderea informatiei primite (fisier text)
# ============================================================


def salveaza_text(cale, text):
    f = open(cale, "w", encoding="utf-8")
    f.write(text)
    f.close()


def deschide_text(cale):
    f = open(cale, "r", encoding="utf-8")
    text = f.read()
    f.close()
    return text


# ============================================================
# e. Inchiderea conexiunilor cu aplicatia externa
# ============================================================


def deconecteaza():
    for nume in conexiuni:
        conexiuni[nume].close()
        jurnal.append("Deconectat de la " + SERVERE[nume])
    conexiuni.clear()
