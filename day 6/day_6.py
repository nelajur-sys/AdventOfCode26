datoteka = "day 6/input-4.txt"
testna_datoteka = "day 6/test.txt"


def navodila (file):
    delo = []
    with open(file, 'r') as dat:
        for vrstica in dat:
            delo.append(vrstica.strip())
    return delo

def povezave_f(seznam):
    slovar = {}
    for element in seznam:
        par = element.split("-")
        for povezava in par[1].split(","):
            if int(par[0]) in slovar.keys():
                if int(povezava) not in slovar[int(par[0])]:
                    slovar[int(par[0])] = slovar[int(par[0])] + [int(povezava)]
            elif int(par[0]) not in slovar.keys():
                slovar[int(par[0])] = [int(povezava)]
            if int(povezava) in slovar.keys():
                if int(par[0]) not in slovar[int(povezava)]:
                    slovar[int(povezava)] = slovar[int(povezava)] + [int(par[0])]
            elif int(povezava) not in slovar.keys():
                slovar[int(povezava)] = [int(par[0])]
    return slovar


def zmanjsaj (slovar):
    nov_slovar = {k: v.copy() for k, v in slovar.items()}
    odstranjeni = []
    for k, v in slovar.items():
        if len(v) < 4:
            nov_slovar.pop(k)
            odstranjeni.append(k)
    for k, v in nov_slovar.items():
        for element in odstranjeni:
            if element in v:
                v.remove(element)
    return nov_slovar


# slovar = povezave_f(navodila(datoteka))
# while len(slovar) != 1:
#     slovar = zmanjsaj(slovar)
# odgovor1 = slovar.keys()

# DRUGI DEL

povezave = povezave_f(navodila(datoteka))
# povezave = povezave_f(navodila(testna_datoteka))
slovar_povezav = povezave_f(navodila(datoteka))
# slovar_povezav = povezave_f(navodila(testna_datoteka))

def test(slovar):
    dva = 0
    tri = 0
    stiri = 0
    for k, v in slovar.items():
        if len(v) == 2:
            dva += 1
        elif len(v) == 3:
            tri += 1
        elif len(v) == 4:
            stiri += 1
    return (dva, tri, stiri)


def zgradi_obroc (slovar):
    m = int(len(slovar.keys()) ** (1/2))
    obroc = []
    for k, v in slovar.items():
        if len(v) == 2:
            obroc = [k, v[0]]
        elif len(v) == 0:
            return [k]
    while len(obroc) !=  4 * (m - 1):
        for k, v in slovar.items():
            if len(v) < 4 and obroc[-1] in v and k not in obroc:
                obroc.append(k)
    return obroc


def zgradi_obroce (povez): 
    slovar = povez.copy()
    obroci = []
    while len(povez.keys()) != 0:
        obroci.append(zgradi_obroc(povez))
        povez = zmanjsaj(povez)
    povez = slovar_povezav
    return obroci

# podatki = navodila(testna_datoteka)
# povezave = _povezave_f(podatki)

n = int(len(povezave.keys()) ** (1/2))

def zgradi_matriko(seznam):
    matrika = [[[] for _ in range (n)] for _ in range(n)]
    def postavi_obroc (i, sez):
        if len(sez) == 1:
            matrika[int(n / 2)][int(n / 2)] = sez[0]
        else:
            for j in range(int(len(sez) / 4)):
                # VMES VRNE NEKI PRAZNE, PRVI OBROČ JE PRAV
                matrika[i][i + j] = sez[j]
                matrika[i + j][n - i - 1] = sez[j + (int(len(sez) / 4))]
                matrika[n - i - 1][n - i - 1 -j] = sez[j + 2 * (int(len(sez) / 4))]
                matrika[n - i - 1 - j][i] = sez[j + 3 * (int(len(sez) / 4))]
    k = 0
    for obroc in seznam:
        # UREDI ŠE SIMETRIJE
        if matrika == [[[] for _ in range (n)] for _ in range(n)]:
            postavi_obroc(k, obroc)
        else:
            postavi_obroc(k, izberi_simetrijo(slovar_povezav, obroc, k, matrika))
        k += 1
    return matrika

def izberi_simetrijo(slovar, seznam, k, matr):
    cetrt = int(len(seznam) / 4) 
    moznosti = [seznam, seznam[cetrt:] + seznam[:cetrt],seznam[(2 * cetrt):] + seznam[:(2 * cetrt)], seznam[(3 * cetrt):] + seznam[:(3 * cetrt)]]
    nove_moznosti = moznosti.copy()
    for element in moznosti:
        nove_moznosti.append([element[0]] + list(reversed(element[1:])))

    for element in nove_moznosti:
        if element[0] in slovar[matr[k - 1][k]]:
            if element[cetrt] in slovar[matr[k - 1][k + cetrt]]:
                return element




# zgradi_matriko(zgradi_obroce(povezave))

matrika = zgradi_matriko(zgradi_obroce(povezave))


def zarotiraj_matriko(mat):
    matrika = [[[] for _ in range (n)] for _ in range(n)]
    for i in range(len(mat)):
        for j in range(len(mat[0])):
            matrika[j][n - i - 1] = mat[i][j]
    return matrika


def zrcali_matriko(mat):
    matrika = []
    for vrstica in mat:
        matrika.append(list(reversed(vrstica)))
    return matrika

def koordinate(matrika, n):
    for i in range(len(matrika)):
        for j in range(len(matrika[0])):
            if matrika[i][j] == n:
                return (i, j)

def orientiraj(matr):
    matrika = matr.copy()
    # PRVO i:
    while not (koordinate(matrika, 3))[0] > (koordinate(matrika, 1))[0] > (koordinate(matrika, 2))[0]:
        matrika = zarotiraj_matriko(matrika)
    # POTEM j:
    if not (koordinate(matrika, 2))[0] > (koordinate(matrika, 3))[0] > (koordinate(matrika, 1))[0]:
        matrika = zrcali_matriko(matrika)
    return matrika

matrika = orientiraj(matrika)
koordinate(matrika, 1)
koordinate(matrika, 2)
koordinate(matrika, 3)
# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.

def resitev(matrika):
    zamik_i = 47 - koordinate(matrika, 1)[0]
    zamik_j = 30 - koordinate(matrika, 1)[1]
    kje = []
    for i in range(len(matrika)):
        for j in range(len(matrika[0])):
            if matrika[i][j] == 2026:
                kje = [i + zamik_i, j + zamik_j]
                return kje

def razdalja (a, b):
    return (koordinate(matrika, a)[0] - koordinate(matrika, b)[0]) ** 2 + (koordinate(matrika, a)[1] - koordinate(matrika, b)[1]) ** 2


# povezave
def najvecji_test(matrika):
    prekrski = 0
    def sosed(i, j):
        sosedi = []
        if i == 0 and j == 0:
            sosedi = [matrika[0][1], matrika[1][0]]
        elif i == n - 1 and j == 0:
            sosedi = [matrika[n - 2][0], matrika[n - 1][1]]
        elif i == 0 and j == n - 1:
            sosedi = [matrika[0][n - 2], matrika[1][n - 1]]
        elif i == n - 1 and j == n - 1:
            sosedi = [matrika[n - 2][n - 1], matrika[n - 1][n - 2]]
        elif i == 0:
            sosedi = [matrika[0][j - 1], matrika[0][j + 1], matrika[1][j]]
        elif i == n - 1:
            sosedi = [matrika[n - 1][j - 1], matrika[n - 1][j + 1], matrika[n - 2][j]]
        elif j == 0:
            sosedi = [matrika[i - 1][j], matrika[i + 1][j], matrika[i][j+ 1]]
        elif j == n - 1:
            sosedi = [matrika[i - 1][j], matrika[i + 1][j], matrika[i][j- 1]]
        else:
            sosedi = [matrika[i - 1][j], matrika[i + 1][j], matrika[i][j- 1], matrika[i][j+ 1]]
        return sosedi
    for i in range(len(matrika)):
        for j in range(len(matrika[0])):
            if sorted(sosed(i, j)) != sorted(povezave[matrika[i][j]]):
                prekrski += 1
    return prekrski


