
class Ia():
    def __init__(self, name, player, enemy):
        self.name = name
        self.player = player
        self.enemy = enemy

    def evaluate(self):

        golpe = max(0, self.player.atk - self.enemy.df)
        recibido = max(0, self.enemy.atk - self.player.df)
        
        score = golpe - recibido
        return score


    def minimax(self, node):
        # Base condition
        if node.depth == 0 or not node.children:
            node.value = self.evaluate(node.player_obj, node.enemy_obj)
            return node.value

        if node.maximizing:
            best_value = float('-inf')
            for child in node.children:
                val = self.minimax(child)
                best_value = max(best_value, val)
            node.value = best_value
            return best_value

        else:
            best_value = float('inf')
            for child in node.children:
                val = self.minimax(child)
                best_value = min(best_value, val)
            node.value = best_value
            return best_value
