class Node:
    def __init__(self, player_obj, enemy_obj, depth, maximizing_player):
        self.player_obj = player_obj
        self.enemy_obj = enemy_obj
        self.depth = depth
        self.maximizing = maximizing_player
        self.children = []
        self.value = None
