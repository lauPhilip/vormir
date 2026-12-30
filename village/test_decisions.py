from decisions import choose_action
from farmer import Farmer
from world import World

def test_hungry_farmer_eats_when_there_is_food():
    farmer = Farmer(x=0,y=0, hunger=90)
    world = World(width=10, height=10, food=5)
    assert choose_action(farmer, world) == "eat"
    
def test_tired_farmer_sleeps():
    farmer = Farmer(x=0,y=0, tiredness=90)
    world = World(width=10, height=10)
    assert choose_action(farmer, world) == "sleep"
    
def test_rested_farmer_harvest_ripe_wheat():
    farmer = Farmer(x=0,y=0)
    world = World(width=10,height=10)
    world.plant(1,0)
    for _ in range(3):
        world.tick()
    assert choose_action(farmer,world) == "harvest"
    
def test_rested_farmer_plants_when_nothing_is_ripe():
    farmer = Farmer(x=0,y=0)
    world = World(width=10,height=10)
    assert choose_action(farmer,world) == "plant"

def test_starving_and_exhausted_farmer_with_empty_store_and_ripe_wheat():
    farmer = Farmer(x=0,y=0, tiredness=90, hunger=90)                  
    world = World(width=10,height=10, food=0)                   
    world.plant(10,10)
    for _ in range(4):
        world.tick()
    assert choose_action(farmer, world) == "sleep"