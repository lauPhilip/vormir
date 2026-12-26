from world import World

def test_new_world_has_no_crops():
    world = World(width=4, height=3)
    assert world.crops == {}
    
def test_plant_puts_wheat_on_a_tile():
    world = World(width=4, height=3)
    world.plant(2,1)
    assert world.crops[(2,1)].stage == "planted"
    
def test_tick_grows_every_crop():
    world = World(width=4, height=3)
    world.plant(0,0)
    world.plant(2,1)
    world.tick()
    assert world.crops[(0, 0)].stage == "growing"
    assert world.crops[(2, 1)].stage == "growing"
    
def test_new_world_has_a_farmer_in_the_right_corner():
    world = World(width=4, height=3)
    assert (world.farmer.x, world.farmer.y) == (0,0)