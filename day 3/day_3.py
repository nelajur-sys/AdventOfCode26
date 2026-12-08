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
            for k in range(1, min(n - i, m - j)):
                if matrika[i + k][j] == "#" and matrika[i][j + k] == "#" and matrika[i + k][j + k] == "#":
                    kvadratki += 1
print(kvadratki)