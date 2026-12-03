# Lucrarea de laborator 2 - Paradigma procedurala
# Procedurile care lucreaza cu API-ul extern de vreme Open-Meteo.
#
# Open-Meteo este un API public si gratuit pentru prognoza meteo.
# Nu cere cheie sau inregistrare. Documentatie: https://open-meteo.com/en/docs
#
# Cum vorbim cu API-ul:
#   1. ne conectam la servere                          -> conecteaza()
#   2. trimitem o cerere (ce vrem sa aflam)            -> trimite_cerere()
#   3. citim raspunsul serverului                      -> citeste_raspuns()
#   4. la final inchidem conexiunile                   -> deconecteaza()

import http.client
import json
import os
import ssl
import unicodedata
from urllib.parse import quote

CERTIFICATE_MAC = "/etc/ssl/cert.pem"

# Open-Meteo are trei servere:
SERVERE = {
    "orase": "geocoding-api.open-meteo.com",    # cautarea oraselor (coordonate)
    "vreme": "api.open-meteo.com",              # vremea si prognoza
    "aer":   "air-quality-api.open-meteo.com",  # calitatea aerului
}

# Variabile globale
conexiuni = {}          # conexiunile deschise: {"orase": ..., "vreme": ..., "aer": ...}
jurnal = []             # aici scriem tot ce trimitem si primim


def scrie_in_jurnal(mesaj):
    jurnal.append(mesaj)


# ============================================================
# a. Conectarea si transmiterea informatiei
# ============================================================

# Conexiunea este securizata (HTTPS), deci avem nevoie de certificate.
# Python instalat de pe python.org pe Mac uneori nu are certificatele lui,
# atunci le luam pe cele ale sistemului macOS.
def creeaza_context_ssl():
    context = ssl.create_default_context()
    if context.cert_store_stats()["x509_ca"] == 0 and os.path.exists(CERTIFICATE_MAC):
        context.load_verify_locations(CERTIFICATE_MAC)
    return context


def conecteaza():
    context = creeaza_context_ssl()
    for nume in SERVERE:
        conexiune = http.client.HTTPSConnection(SERVERE[nume], timeout=15, context=context)
        conexiune.connect()
        conexiuni[nume] = conexiune
        scrie_in_jurnal("Conectat la " + SERVERE[nume])


def este_conectat():
    return len(conexiuni) > 0


# Transmitem cererea catre server. "cale" spune ce vrem sa aflam.
def trimite_cerere(server, cale):
    conexiuni[server].request("GET", cale)
    scrie_in_jurnal("→ Trimis:  " + SERVERE[server] + cale)


# ============================================================
# b. Citirea informatiei din aplicatia externa
# ============================================================

# Citim raspunsul serverului. Intoarce (cod, continut).
# Codul 200 inseamna "totul e bine".
def citeste_raspuns(server):
    raspuns = conexiuni[server].getresponse()
    continut = raspuns.read()
    scrie_in_jurnal("← Primit:  %d %s, %d octeți" % (raspuns.status, raspuns.reason, len(continut)))
    return raspuns.status, continut


# Trimite cererea si citeste raspunsul.
# Daca serverul a inchis conexiunea intre timp, ne reconectam si incercam inca o data.
def cere(server, cale):
    try:
        trimite_cerere(server, cale)
        return citeste_raspuns(server)
    except (http.client.HTTPException, OSError):
        scrie_in_jurnal("Conexiunea s-a întrerupt, ne reconectăm...")
        conexiuni[server].close()
        conexiuni[server].connect()
        trimite_cerere(server, cale)
        return citeste_raspuns(server)


# Cere date in format JSON si le transforma intr-un dictionar Python.
def cere_json(server, cale):
    cod, continut = cere(server, cale)
    if cod != 200:
        raise ValueError("Serverul a răspuns cu eroarea %d" % cod)
    return json.loads(continut)


# Scoate diacriticele si face literele mici:  "Bălţi" -> "balti"
def fara_diacritice(text):
    rezultat = ""
    for c in unicodedata.normalize("NFD", text.lower()):
        if not unicodedata.combining(c):     # sarim semnele de deasupra/dedesubt
            rezultat = rezultat + c
    return rezultat


# Gaseste orasul si coordonatele lui (latitudine, longitudine).
# API-ul intoarce mai multe orase, cel mai mare primul (ex: "Balti" -> Baltimore).
# De aceea: daca exista un oras din Moldova cu exact acest nume, il alegem pe el,
# altfel luam primul oras din lista.
def cauta_oras(nume):
    cale = "/v1/search?count=10&language=en&name=" + quote(nume.strip())
    scrie_in_jurnal("")
    scrie_in_jurnal("Căutăm orașul «%s»" % nume.strip())
    date = cere_json("orase", cale)
    if "results" not in date:
        raise ValueError("Orașul «%s» nu a fost găsit." % nume)
    r = date["results"][0]
    for oras in date["results"]:
        if oras.get("country_code") == "MD" and \
                fara_diacritice(oras["name"]) == fara_diacritice(nume.strip()):
            r = oras
            break
    return {
        "nume": r["name"],
        "tara": r.get("country", ""),
        "latitudine": r["latitude"],
        "longitudine": r["longitude"],
    }


def coordonate(oras):
    return "latitude=%s&longitude=%s" % (oras["latitudine"], oras["longitudine"])


# ============================================================
# Descrierea vremii dupa cod (codurile WMO folosite de Open-Meteo)
# ============================================================

CODURI_VREME = {
    0: "senin", 1: "predominant senin", 2: "parțial înnorat", 3: "înnorat",
    45: "ceață", 48: "ceață cu chiciură",
    51: "burniță slabă", 53: "burniță", 55: "burniță puternică",
    56: "burniță înghețată", 57: "burniță înghețată puternică",
    61: "ploaie slabă", 63: "ploaie", 65: "ploaie puternică",
    66: "ploaie înghețată", 67: "ploaie înghețată puternică",
    71: "ninsoare slabă", 73: "ninsoare", 75: "ninsoare puternică", 77: "grăunțe de zăpadă",
    80: "averse slabe", 81: "averse", 82: "averse puternice",
    85: "averse de zăpadă", 86: "averse puternice de zăpadă",
    95: "furtună", 96: "furtună cu grindină", 99: "furtună puternică cu grindină",
}


def descrie_vremea(cod):
    if cod in CODURI_VREME:
        return CODURI_VREME[cod]
    return "cod %s" % cod


# ============================================================
# d. Operatii prin API (fiecare este o procedura separata)
# ============================================================

# Operatia 1: vremea in acest moment
def vremea_acum(oras):
    cale = ("/v1/forecast?" + coordonate(oras) + "&timezone=auto"
            "&current=temperature_2m,apparent_temperature,relative_humidity_2m,"
            "wind_speed_10m,weather_code")
    scrie_in_jurnal("")
    scrie_in_jurnal("Operația 1: vremea acum în " + oras["nume"])
    c = cere_json("vreme", cale)["current"]
    return {
        "Ora": c["time"].replace("T", " "),
        "Cerul": descrie_vremea(c["weather_code"]),
        "Temperatura": "%s °C" % c["temperature_2m"],
        "Se simte ca": "%s °C" % c["apparent_temperature"],
        "Umiditatea": "%s %%" % c["relative_humidity_2m"],
        "Vântul": "%s km/h" % c["wind_speed_10m"],
    }


# Operatia 2: prognoza pe 7 zile
def prognoza_pe_zile(oras, zile=7):
    cale = ("/v1/forecast?" + coordonate(oras) + "&timezone=auto&forecast_days=%d"
            "&daily=weather_code,temperature_2m_min,temperature_2m_max,precipitation_sum" % zile)
    scrie_in_jurnal("")
    scrie_in_jurnal("Operația 2: prognoza pe %d zile în %s" % (zile, oras["nume"]))
    d = cere_json("vreme", cale)["daily"]
    rezultat = []
    for i in range(len(d["time"])):
        rezultat.append("%s:  %5.1f … %5.1f °C,  precipitații %4.1f mm,  %s" % (
            d["time"][i], d["temperature_2m_min"][i], d["temperature_2m_max"][i],
            d["precipitation_sum"][i], descrie_vremea(d["weather_code"][i])))
    return rezultat


# Operatia 3: prognoza pe urmatoarele ore
def prognoza_pe_ore(oras, ore=24):
    cale = ("/v1/forecast?" + coordonate(oras) + "&timezone=auto&forecast_days=2"
            "&current=temperature_2m"
            "&hourly=temperature_2m,precipitation_probability,weather_code")
    scrie_in_jurnal("")
    scrie_in_jurnal("Operația 3: prognoza pe %d de ore în %s" % (ore, oras["nume"]))
    date = cere_json("vreme", cale)
    h = date["hourly"]
    ora_curenta = date["current"]["time"][:13] + ":00"    # ex: "2026-12-03T09:00"

    # cautam pozitia orei curente in lista
    start = 0
    while start < len(h["time"]) and h["time"][start] < ora_curenta:
        start = start + 1

    rezultat = []
    for i in range(start, min(start + ore, len(h["time"]))):
        rezultat.append("%s:  %5.1f °C,  șansă de precipitații %3s %%,  %s" % (
            h["time"][i].replace("T", " "), h["temperature_2m"][i],
            h["precipitation_probability"][i], descrie_vremea(h["weather_code"][i])))
    return rezultat


# Operatia 4: calitatea aerului
def calitatea_aerului(oras):
    cale = "/v1/air-quality?" + coordonate(oras) + "&timezone=auto&current=european_aqi,pm10,pm2_5"
    scrie_in_jurnal("")
    scrie_in_jurnal("Operația 4: calitatea aerului în " + oras["nume"])
    c = cere_json("aer", cale)["current"]
    indice = c["european_aqi"]
    return {
        "Ora": c["time"].replace("T", " "),
        "Indicele european (AQI)": "%s — %s" % (indice, apreciaza_aerul(indice)),
        "Particule PM10": "%s μg/m³" % c["pm10"],
        "Particule PM2.5": "%s μg/m³" % c["pm2_5"],
    }


def apreciaza_aerul(indice):
    if indice is None:
        return "necunoscut"
    if indice <= 20:
        return "foarte bun"
    if indice <= 40:
        return "bun"
    if indice <= 60:
        return "mediu"
    if indice <= 80:
        return "slab"
    if indice <= 100:
        return "foarte slab"
    return "extrem de slab"


# ============================================================
# c. Salvarea si deschiderea informatiei primite (fisier .json)
# ============================================================

def salveaza_date(cale, date):
    f = open(cale, "w", encoding="utf-8")
    json.dump(date, f, ensure_ascii=False, indent=2)
    f.close()


def deschide_date(cale):
    f = open(cale, "r", encoding="utf-8")
    date = json.load(f)
    f.close()
    return date


# ============================================================
# e. Inchiderea conexiunilor cu aplicatia externa
# ============================================================

def deconecteaza():
    scrie_in_jurnal("")
    for nume in list(conexiuni):
        conexiuni[nume].close()
        del conexiuni[nume]
        scrie_in_jurnal("Deconectat de la " + SERVERE[nume])
