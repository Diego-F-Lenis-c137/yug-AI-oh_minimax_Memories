def evaluate(player, enemy):
   
    damage_dealt = max(0, player.atk - enemy.df)
    damage_received = max(0, enemy.atk - player.df)
    
    score = damage_dealt - damage_received
    return score


def minimax(node):
    # Base condition
    if node.depth == 0 or not node.children:
        node.value = evaluate(node.player_obj, node.enemy_obj)
        return node.value

    if node.maximizing:
        best_value = float('-inf')
        for child in node.children:
            val = minimax(child)
            best_value = max(best_value, val)
        node.value = best_value
        return best_value

    else:
        best_value = float('inf')
        for child in node.children:
            val = minimax(child)
            best_value = min(best_value, val)
        node.value = best_value
        return best_value
