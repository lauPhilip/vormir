from render import render
from world import World

def test_empty_world_is_all_dots():
    world = World(width=3, height=2)
    assert render(world) == "...\n..."
    
def test_planted_wheat_shows_in_the_right_place():
    world = World(width=3, height=2)
    world.plant(2,0)
    assert render(world) == "..,\n..."
    
def test_ripe_wheat_is_a_capital_w():
    world = World(width=3, height=2)
    world.plant(0,1)
    for _ in range(3):
        world.tick()
    assert render(world) == "...\nW.."