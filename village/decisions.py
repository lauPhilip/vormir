HUNGRY = 70
TIRED = 80

def choose_action(farmer, world):
    if farmer.hunger >= HUNGRY and world.food > 0:
        return "eat"
    if farmer.tiredness >= TIRED:
        return "sleep"