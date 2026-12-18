from crops import Wheat

def test_new_wheat_is_planted():
    assert Wheat(growth_time=3).stage == "planted"
    
def test_wheat_grows_when_ripens():
    wheat = Wheat(growth_time=3)
    wheat.tick()
    assert wheat.stage == "growing"
    wheat.tick()
    wheat.tick()
    assert wheat.stage == "ripe"
    
def test_ripe_wheat_stays_ripe():
    wheat = Wheat(growth_time=3)
    for _ in range(10):
        wheat.tick()
    assert wheat.stage == "ripe"