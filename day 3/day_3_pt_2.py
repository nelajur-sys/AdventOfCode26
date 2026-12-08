datoteka = "day 3/input-2.txt"

def razdeli (niz):
    if len(niz) == 1:
        return [niz]
    return [niz[0]] + razdeli (niz[1:])

def navodila (file):
    delo = []
    with open(file, 'r') as dat:
        for vrstica in dat:
            delo.append(razdeli(vrstica.strip()))
    return delo

# navodila("day 3/testni_primer.txt")

matrika = navodila(datoteka)
# matrika = navodila("day 3/testni_primer.txt")
n = len(matrika)
m = len(matrika[0])
kvadratki = 0
for i in range(n):
    for j in range(m):
        if matrika[i][j] == "#":
            for k1 in range(n):
                for k2 in range(m):
                    if (k1, k2) != (0, 0):
                        if k1 <= j and i + k1 + k2 < n and j + k2 < n:
                            prvi = matrika[i + k2][j - k1]
                            drugi = matrika[i + k1 + k2][j + k2 - k1]
                            tretji = matrika[i + k1][j + k2]
                            if prvi == "#" and drugi == "#" and tretji == "#":
                                kvadratki += 1

diamanti_steti = 0
for i in range(n):
    for j in range(m):
        if matrika[i][j] == "#":
            for k in range(1, n):
                if k <= j and i + k + k < n and j + k < n:
                    prvi = matrika[i + k][j - k]
                    drugi = matrika[i + k + k][j]
                    tretji = matrika[i + k][j + k]
                    if prvi == "#" and drugi == "#" and tretji == "#":
                        diamanti_steti += 1
pravi_steti = 0
for i in range(n):
    for j in range(m):
        if matrika[i][j] == "#":
            for k in range(1, min(n - i, m - j)):
                if matrika[i + k][j] == "#" and matrika[i][j + k] == "#" and matrika[i + k][j + k] == "#":
                    pravi_steti += 1

print(kvadratki - pravi_steti)
# DIAMANTKOV BI MOGL BIT 35

196