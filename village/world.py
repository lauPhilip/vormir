from dataclasses import dataclass, field
from crops import Wheat
from farmer import Farmer

def starting_farmer():
    return Farmer(0,0)


@dataclass
class World:
    width: int
    height: int
    crops: dict = field(default_factory=dict)
    farmer: Farmer = field(default_factory=starting_farmer)
    
    def plant(self, x, y):
        self.crops[(x,y)] = Wheat(growth_time=3)
        
    def tick(self):
        for crop in self.crops.values():
            crop.tick()
        self.farmer.step_towards(5,3)