from decisions import choose_action
from farmer import Farmer
from world import World

def test_hungry_farmer_eats_when_there_is_food():
    farmer = Farmer(x=0,y=0, hunger=90)
    world = World(width=10, height=10, food=5)
    assert choose_action(farmer, world) == "eat"