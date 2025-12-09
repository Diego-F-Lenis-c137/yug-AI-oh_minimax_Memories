import random
from src.objects import card as cd
def read_csv_as_list(path):
  
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]


    rows = [line.split(",") for line in lines]
    return rows


def genDeck(n_cards):

    rows = read_csv_as_list("res/info/cartas.csv")

    if n_cards > len(rows):
        raise ValueError("Not enough cards in CSV!")

    selected = random.sample(rows, n_cards)

    deck = []
    for row in selected:
        name, atk, df, attr, typ, img = row
        print(name, atk, df, attr, typ, img)
        card = cd.Card(name, int(atk), int(df), attr, typ, img)

        deck.append(card)

    return deck
