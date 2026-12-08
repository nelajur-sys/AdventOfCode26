datoteka = "day 5/input-3.txt"
testni_input = "day 5/test.txt"

def izlusci (niz):
    rezultat = []
    stanje = False
    trenutni = ""
    for i in range(len(niz)):
        if niz[i] == "[":
            stanje = True
        elif niz[i] == "]":
            stanje = False
            rezultat.append(trenutni)
            trenutni = ""
        elif stanje:
            trenutni += niz[i]
    return rezultat


def navodila (file):
    with open(file, 'r') as dat:
        for vrstica in dat:
            return izlusci(vrstica.strip())

def le_cifra (n, vhod):
    return int(str(vhod) + str(n))

def mnozenje (n, vhod):
    return n * vhod

def deljenje (vhod, n):
    return vhod // n

def menjava(a, b, vhod):
    nov = ""
    A = str(a)
    B = str(b)
    VHOD = str(vhod)
    for i in range(len(VHOD)):
        if VHOD[i] == A:
            nov += B
        else:
            nov += VHOD[i]
    return int(nov)

def octal (n):
    niz = oct(n)
    return int(niz[2:])

def bksp (vhod):
    if len(str(vhod)) == 1:
        return 0
    return int((str(vhod))[:-1])



def uporabi_gumb(gumb, stevilo):
    if gumb == 'oct':
        return octal(stevilo)
    elif gumb == 'bksp':
        return bksp(stevilo)
    elif '->' in gumb:
        return menjava(int(gumb[0]), int(gumb[-1]), stevilo)
    elif '/' in gumb:
        return deljenje (stevilo, int(gumb[1:]))
    elif '*' in gumb:
        return mnozenje(int(gumb[1:]), stevilo)
    else:
        return le_cifra(gumb, stevilo)
    
def vse_mozne_stevilke (seznam_gumbov):
    slovar = {}
    st0 = 0
    for gumb1 in seznam_gumbov:
        st1 = uporabi_gumb(gumb1, st0)
        if st1 not in slovar.keys():
            slovar[st1] = [gumb1]
        for gumb2 in seznam_gumbov:
            st2 = uporabi_gumb(gumb2, st1)
            if st2 not in slovar.keys():
                slovar[st2] = [gumb1, gumb2]
            for gumb3 in seznam_gumbov:
                st3 = uporabi_gumb(gumb3, st2)
                if st3 not in slovar.keys():
                    slovar[st3] = [gumb1, gumb2, gumb3]
    return slovar.keys()

test = vse_mozne_stevilke(navodila(testni_input))

odgovor_prvi_del = sum(vse_mozne_stevilke(navodila(datoteka)))

# DRUGI DEL

def kopiraj(slovar):
    resitev = []
    for k in slovar.keys():
        resitev.append(k)
    return resitev

def vse_mozne_stevilke_2 (seznam_gumbov, vhodni_slovar):
    slovar = vhodni_slovar
    if slovar == {}:
        st = 0
        for gumb1 in seznam_gumbov:
            st1 = uporabi_gumb(gumb1, st)
            if st1 not in slovar.keys() and st1 < 10000:
                slovar[st1] = [gumb1]
    else:
        a = kopiraj(slovar)
        for st0 in a:
            for gumb1 in seznam_gumbov:
                st1 = uporabi_gumb(gumb1, st0)
                if st1 not in slovar.keys() and st1 < 10000:
                    slovar[st1] = [gumb1]
    return slovar

stanje = True
vhodni_slovar = {}
i = 0
while stanje:
    i += 1
    a = vhodni_slovar.copy()
    vse_mozne_stevilke_2(navodila(datoteka), vhodni_slovar)
    if vhodni_slovar == a:
        stanje = False




print(sum(vhodni_slovar.keys()))
