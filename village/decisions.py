HUNGRY = 70

def choose_action(farmer, world):
    if farmer.hunger >= HUNGRY and world.food > 0:
        return "eat"