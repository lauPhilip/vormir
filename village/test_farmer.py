from farmer import Farmer

def test_farmer_steps_right():
    farmer = Farmer(x=0, y=0)
    farmer.step_towards(2,0)
    assert (farmer.x, farmer.y) == (1,0)