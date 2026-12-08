datoteka = "day 4/input-2.txt"
# datoteka = "day 4/test.txt"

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

delo = navodila(datoteka)
barve = "roygbv"

def na_posamicnem (seznam):
    n = len(seznam)
    for i in range(1, n + 1):
        m = n // i
        ostanek = i - n + m * i
        delo = seznam + (ostanek * ['?'])
        seznami = []
        for j in range(m + 1):
            seznami.append(delo[(j * i):((j + 1) * i)])
        stanje = True
        for indeks in range(i):
            kateri_je = '?'
            for k in range(len(seznami)):
                if seznami[k][indeks] in barve and kateri_je == '?':
                    kateri_je = seznami[k][indeks]
                elif seznami[k][indeks] in barve and seznami[k][indeks] != kateri_je:

                    stanje = False
        if stanje:
            return i

vrednosti = []
for element in delo:
    vrednosti.append(na_posamicnem(element))

prvi_del_resitev = sum(vrednosti)

# 2. DEL
novo_delo = []
for element in delo:
    novo_delo += element

drugi_del_resitev = na_posamicnem(novo_delo)