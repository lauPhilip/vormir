HUNGRY = 70
TIRED = 80

def choose_action(farmer, world):
    if farmer.hunger >= HUNGRY and world.food > 0:
        return "eat"
    elif farmer.tiredness >= TIRED:
        return "sleep"
    elif world.nearest_ripe_wheat(farmer.x,farmer.y) is not None:
        return "harvest"
    else:
        return "plant"