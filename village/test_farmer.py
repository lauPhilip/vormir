from farmer import Farmer

def test_farmer_steps_right():
    farmer = Farmer(x=0, y=0)
    farmer.step_towards(2,0)
    assert (farmer.x, farmer.y) == (1,0)
    
def test_farmer_steps_left():
    farmer = Farmer(x=1, y=0)
    farmer.step_towards(0,0)
    assert (farmer.x, farmer.y) == (0,0)
    
def test_farmer_steps_up():
    farmer = Farmer(x=3, y=3)
    farmer.step_towards(3,1)
    assert (farmer.x,farmer.y) == (3,2)
    
def test_farmer_arrives_and_stays():
    farmer = Farmer(x=0, y=0)
    for _ in range(10):
        farmer.step_towards(2,1)
    assert(farmer.x, farmer.y) == (2,1)
    
def test_new_farmer_has_no_task():
    farmer = Farmer(x=0, y=0)
    assert farmer.task is None

def test_new_farmer_is_not_hungry():
    farmer = Farmer(x=0, y=0)
    assert farmer.hunger == 0

def test_new_farmer_is_not_tired():
    farmer = Farmer(x=0, y=0)
    assert farmer.tiredness == 0
    
def test_farmer_gets_hungrier_and_more_tired_each_tick():
    farmer = Farmer(x=0, y=0)
    farmer.tick()
    assert farmer.hunger == 5
    assert farmer.tiredness == 5
    
def test_eating_makes_the_farmer_less_hungry():
    farmer = Farmer(x=0,y=0,hunger=90)
    farmer.eat()
    assert farmer.hunger == 60
    
def test_eating_never_takes_hunger_below_zero():
    farmer = Farmer(x=0,y=0,hunger=20)
    farmer.eat()
    assert farmer.hunger == 0

def test_needs_never_go_above_100():
    farmer = Farmer(x=0,y=0,tiredness=98,hunger=98)
    farmer.tick()
    assert farmer.tiredness == 100
    assert farmer.hunger == 100
    
def test_resting_makes_the_farmer_fresh_again():
    farmer = Farmer(x=0,y=0, tiredness=90)
    farmer.rest()
    assert farmer.tiredness == 0