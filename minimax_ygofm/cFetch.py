import ygojson as ygodb

indiv = "/home/diegono/Documents/VI/IA/minimax_ygofm/res/individuals"
agreg = "/home/diegono/Documents/VI/IA/minimax_ygofm/res/agregated"

db = ygodb.load_from_internet(individuals_dir=indiv, aggregates_dir=agreg)

# Access card data (e.g., print all card names in English)
for card in db.cards:
    print(card.text[ygodb.Language.ENGLISH].name) 