class Player():
    def __init__(self, name, deck, hand, cem, summoned):
        self.name = name
        self.deck = deck
        self.hand = hand
        self.cem = cem
        self.summoned = summoned

    def play(self, enemy):
        action = int(input("1. Invocar 2. Atacar 3. Cambiar posicion 4. Fusion"))
        if action == 1:
            return self.summon()
        elif action == 2:
            return self.atack(enemy)
        elif action == 4:
            None # Fusion logic to be implemented
        
    def summon(self):
        selected = self.hand[int(input("indice de carta en mano"))]  # Example: always selects the first card from deck2
        self.hand.remove(selected)
        self.summoned.append(selected)
        return selected
    
    def atack(self, enemy):
        if self.summoned.__len__() > 0:
            selected = self.summoned[int(input("indice de atacante"))]  # Example: always selects the first card from deck2
            target = enemy.summoned[int(input("indice de objetivo"))]  # Example: always selects the first card from deck2
            
            if selected.atk > target.df: 
                
                target.destroy()
                target.df -= selected.atk
            
            elif selected.atk < target.df:
                selected.destroy()
                selected.atk -= target.df

            else:
                return 0
    def evalatack(self, enemy):
        if self.summoned.__len__() > 0:
            selected = self.summoned[int(input("indice de atacante"))]  # Example: always selects the first card from deck2
            target = enemy.summoned[int(input("indice de objetivo"))]  # Example: always selects the first card from deck2
          
            if selected.atk > target.df: 
                return selected.atk - target.df
            elif selected.atk < target.df:
                return -(target.df - selected.atk)
            else:
                return 0
            

            
        
    