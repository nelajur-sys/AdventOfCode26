datoteka = "day 2/input-2.txt"

def navodila (file):
    delo = ""
    with open(file, 'r') as dat:
        for vrstica in dat:
            delo += vrstica.strip()
    return delo

# roygbv
def build_slovar():
    ena = ["ro", "oy", "yg", "gb", "bv", "vr"]
    dva = ["ry", "og", "yb", "gv", "br", "vo"]
    tri = ["rg", "ob", "yv", "gr", "bo", "vy"]
    stiri = ["rb", "ov", "yr", "go", "by", "vg"]
    pet = ["rv", "or", "yo", "gy", "bg", "vb"]
    sest = ["rr", "oo", "yy", "gg", "bb", "vv"]
    slovar = {}
    for i in range(6):
        slovar[ena[i]] = 1
        slovar[dva[i]] = 2
        slovar[tri[i]] = 3
        slovar[stiri[i]] = 4
        slovar[pet[i]] = 5
        slovar[sest[i]] = 6
    return slovar


def rekurzija (navodila, dolzina, slovar):
    if len(navodila) == 1:
        return dolzina
    return rekurzija (navodila[1:], dolzina + slovar[(navodila[:2])], slovar)

slovar = build_slovar()
def resitev (niz):
    return rekurzija("r" + niz, 0, slovar)

slovar_pojavitev = {
    "r": 0,
    "o": 0,
    "y": 0,
    "g": 0,
    "b": 0,
    "v": 0
}

def pojavitve (niz, slovar = {}):
    if len(niz) == 0:
        return slovar
    slovar[niz[0]] += 1
    return pojavitve (niz[1:], slovar)

def sestavi_niz (slovar):
    return slovar["r"] * "r" + slovar["v"] * "v" + slovar["b"] * "b" + slovar["g"] * "g" + slovar["y"] * "y" + slovar["o"] * "o"

def urejen_niz_dolzina(niz):
    urejen_niz = sestavi_niz(pojavitve(niz, slovar_pojavitev))
    return resitev(urejen_niz)

def resitev_brez_maximum_rekurzija_tezava (slovar):
    vsota = 0
    r = 0
    v = 0
    b = 0
    g = 0
    y = 0
    o = 0
    for element in ["r", "v", "b", "g", "y", "o"]:
        if slovar[element] != 0:
            vsota += (slovar[element] - 1) * 6
            match element:
                case "r":
                    r = 1
                case "v":
                    v = 1
                case "b":
                    b = 1
                case "g":
                    g = 1
                case "y":
                    y = 1
                case "o":
                    o = 1
            
    return vsota + resitev(r * "r" + v * "v" + b * "b" + g * "g"+ y * "y"+ o * "o")

def day2_pt2_resitev(niz):
    return resitev_brez_maximum_rekurzija_tezava(pojavitve(niz, slovar_pojavitev))