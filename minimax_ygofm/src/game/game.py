from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent.parent.parent)) 
sys.path.append(str(Path(__file__).parent.parent)) 

import os
clear = lambda: os.system('clear')   

from objects import player as pl
from objects import player as p2
from src import newDeck as nd

from src.objects.ui import gameboard as gb

class Game():
    def __init__(self, n_cards):
        print(f"cartas {n_cards}")
        self.n_cards = n_cards
        self.deck1 = nd.genDeck(self.n_cards)
        self.deck2 = nd.genDeck(self.n_cards)
 
        self.hand1 = []
        self.hand2 = []

        self.summoned1 = []
        self.summoned2 = []

        self.cem1 = []
        self.cem2 = []
        self.turn = 0
        self.plays=None
        self.field = [self.deck1, self.deck2, self.hand1, self.hand2, self.cem1, self.cem2, self.summoned1, self.summoned2]
        self.p1 = pl.Player("😎", self.deck1, self.hand1, self.cem1, self.summoned1)
        self.p2 = p2.Player("🤖", self.deck2, self.hand2, self.cem2, self.summoned2)

        self.interface = gb.GameInterface(self)

    def show_field(self):
        print(f"Turno : {self.turn}")
        
        print("campo")

        print("mazo p1")
        for i in self.deck1:
            print(f"😎🃏 : {str(i)}")
        print("mazo p2")
        for i in self.deck2:
            print(f"🤖🃏 : {str(i)}")
        
        print("mano p1")
        h1 = []
        for i in self.hand1:
            h1.append(i.name)
        print(f"😎✋🏻 : {h1}")
        
        print("mano p2")
        h2 = []
        for i in self.hand2:
            h2.append(i.name)
        print(f"🤖🤚🏻 : {h2}")

        print("cementerio p1")
        for i in self.cem1:
            print(f"😎💀 : {str(i)}")
        print("cementerio p2")
        for i in self.cem2:
            print(f"🤖💀 : {str(i)}")

        print("invocados p1")
        s1 = []
        for i in self.summoned1:
            s1.append(i[0])
        print(f"😎✋🏻 : {s1}")
        
        print("invocados p2")
        s2 = []
        for i in self.summoned2:
            s2.append(i[0])
        print(f"🤖🤚🏻 : {s2}")

    def draw(self, player):
        if player == 1:
            while self.field[2].__len__() < 5:
                print("Robando carta...")
                card = self.field[0].pop(0)
                self.field[2].append(card)
        else:
            while self.field[3].__len__() < 5:
                print("Robando carta...")
                card = self.field[1].pop(0)
                self.field[3].append(card)

    def turns(self):
        
        if self.turn == 0:
            self.show_field()
            self.draw(1)
            self.draw(2)
            self.show_field()
        

        if self.turn % 2 == 0:
            self.show_field()
            self.draw(1)
            self.p1.play(self.p2)
            self.show_field()
            self.turn += 1
            clear()

        else:
            self.show_field()
            self.draw(2)
            self.p2.play(self.p1)
            self.show_field()
            self.turn += 1
            clear()
        self.turns()