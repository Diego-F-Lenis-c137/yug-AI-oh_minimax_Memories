import random as r

rNam = ["DRAGON", "HECHICERO", "HECHICERA", "CABALLERO", "DAMA", "PEON", "NINJA", "BESTIA", "GOBLIN", "TROLL", "ENANO",  "NINFA", "ESPECTRO", "FANTASMA", "ZOMBI", "VAMPIRO", "ESQUELETO", "INSECTO", "LICH", "NIGROMANTE", "PALADIN"]
col = ["ROJO", "NEGRO", "AZUL", "VIOLETA", "VERDE", "BLANCO", "AMARILLO", "ROSA", "DORADO", "PLATEADO", "CELESTE", "BRILLANTE"]
adj = ["OSCURO", "ELECTRICO", "IGNEO", "MALVADO", "PODEROSO", "TEMIBLE", "LETAL", "ENFURECIDO", "GIGANTE", "SOLITARIO", "POSEIDO", "CON PINCHOS", "ATERRADOR", "VENENOSO", "TOXICO", "ESPACIAL"]

def namePick(a, b, c):
    l = r.randint(1, 3)
    if l <= 1 :
        n = r.choice(a)
    elif l == 2 :
        n = r.choice(a) + " " + r. choice(b)
    else:
        n = r.choice(a) + " " + r.choice(a) + " " + r.choice(b)

    if r.choice([0,0,0,1]) == True:
        n += " " + r.choice(c)

    return n

def genDeck(n):
    deck = []
    for _ in range(n):
        name = namePick(rNam, col, adj)
        atk = r.randint(100, 3000)
        df = r.randint(100, 3000)
        atr = r.choice(col)
        type = r.choice(["GUERRERO", "MAGO", "BESTIA", "DRAGON", "INSECTO", "ZOMBI", "ESPIRITUAL", "MAQUINA"])
        star = r.randint(1, 12)
        deck.append((name, atk, df, atr, type, star))
    return deck

if __name__ == "__main__":
    deck = genDeck(n)
    