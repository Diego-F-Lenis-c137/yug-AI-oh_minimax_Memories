
class Ia():
    def __init__(self, name):
        self.name = name

    def play(self, field):
        selected = field[3][0]  # Example: always selects the first card from deck2
        return selected