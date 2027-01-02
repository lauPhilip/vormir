from world import World, distance

SLEEP_TIME = 5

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
    
def test_farmer_walks_towards_ripe_wheat():
    world = World(width=10, height=10)
    world.plant(4,0)
    for _ in range(4):
        world.tick()
    assert (world.farmer.x, world.farmer.y) == (2,0)
    
def test_farmer_stays_put_when_nothing_is_ripe():
    world = World(width=10, height=10)
    world.tick()
    assert (world.farmer.x, world.farmer.y) == (0,0)
    
def test_distance_is_steps_across_plus_steps_down():
    assert distance((0,0),(5,3)) == 8
    assert distance((3,3),(3,1)) == 2
    assert distance((4,2),(1,2)) == 3
    
def test_nearest_ripe_wheat_is_the_closer_of_two():
    world = World(width=10, height=10)
    world.plant(1,1)
    world.plant(8,8)
    for _ in range(3):
        world.tick()
    assert world.nearest_ripe_wheat(0,0) == (1,1)
    
def test_nearest_ripe_wheat_is_none_when_nothing_is_ripe():
    world = World(width=10, height=10)
    world.plant(1,1)
    assert world.nearest_ripe_wheat(0,0) is None
    
def test_new_world_has_no_food():
    world = World(width=10, height=10)
    assert world.food == 0
    
def test_harvesting_ripe_wheat_gives_food_and_clears_the_tile():
    world = World(width=3, height=2)
    world.plant(0,1)
    for _ in range(3):
        world.tick()
    world.harvest(0,1)
    assert world.food == 5
    assert (0, 1) not in world.crops
    
def test_unripe_wheat_cannot_be_harvested():
    world = World(width=3, height=2)
    world.plant(0,1)
    world.harvest(0,1)
    assert world.food == 0
    assert (0,1) in world.crops
    
def test_farmer_gets_a_harvest_task_when_wheat_is_ripe():
    world = World(width=10, height=10)
    world.plant(4, 0)
    for _ in range(3):
        world.tick()
    assert world.farmer.task.kind == "harvest"
    assert world.farmer.task.target == (4, 0)
    
def test_farmer_works_on_his_task_when_he_stands_on_the_target():
    world = World(width=10, height=10)
    world.plant(1,0)
    for _ in range(4):
        world.tick()
    assert (world.farmer.x, world.farmer.y)==(1,0)
    assert world.farmer.task.work_left == 1
    
def test_finished_harvest_task_gives_food_and_frees_the_farmer():
    world = World(width=10, height=10)
    world.plant(1,0)
    for _ in range(5):
        world.tick()
    assert world.food == 5
    assert (1,0) not in world.crops
    assert world.farmer.task is None
    
def test_world_tick_makes_the_farmer_hungrier():
    world = World(width=10, height=10)
    world.tick()
    assert world.farmer.hunger == 5
    
def test_hungry_farmer_eats_from_the_store():
    world = World(width=10, height=10, food=5)
    world.farmer.hunger = 90
    world.tick()
    assert world.food == 4
    assert world.farmer.hunger == 65
    
def test_farmer_remembers_what_he_chose():
    world = World(width=10, height=10, food=5)
    world.farmer.hunger = 90
    world.tick()
    assert world.farmer.action == "eat"    
    
def test_tired_farmer_gets_a_sleep_task():
    world = World(width=10,height=10)
    world.farmer.tiredness = 90
    world.tick()
    assert world.farmer.task.kind == "sleep"
    assert world.farmer.task.target == (0,0)
    
def test_farmer_wakes_up_fresh_after_sleeping():
    world = World(width=10, height=10)
    world.farmer.tiredness = 90
    for _ in range(SLEEP_TIME):           
        world.tick()
    assert world.farmer.tiredness == 0                  
    assert world.farmer.task is None        
    
def test_hungry_farmer_eats_and_does_not_start_a_harvest():
    world = World(width=10, height=10, food=5)
    world.plant(4, 0)
    world.tick()
    world.tick()                      
    world.farmer.hunger = 90
    world.tick()                      
    assert world.farmer.action == "eat"               
    assert world.farmer.task is None                
    
def test_new_world_has_no_soil():
    world = World(width=10,height=10)
    assert world.soil == set()
    
def test_add_soil_makes_a_tile_soil():
    world = World(width=10, height=10)
    world.add_soil(2,1)
    assert (2,1) in world.soil