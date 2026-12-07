propozitie = " invers invers"
cuvinte = propozitie.split()


def inverseaza_cuvant(cuvant):
    if cuvant == "":
        return ""
    return inverseaza_cuvant(cuvant[1:]) + cuvant[0]


def inverseaza_ordinea(cuvinte):
    if cuvinte == []:
        return []
    return inverseaza_ordinea(cuvinte[1:]) + [cuvinte[0]]


def inverseaza_fiecare(cuvinte):
    if cuvinte == []:
        return []

    return [inverseaza_cuvant(cuvinte[0])] + inverseaza_fiecare(cuvinte[1:])


print(" inversa:", inverseaza_ordinea(cuvinte))
print(" inversat:  ", inverseaza_fiecare(cuvinte))
