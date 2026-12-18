from dataclasses import dataclass, field
from crops import Wheat

@dataclass
class World:
    width: int
    height: int
    crops: dict = field(default_factory=dict)
    
    def plant(self, x, y):
        self.crops[(x,y)] = Wheat(growth_time=3)
        
    def tick(self):
        for crop in self.crops.values():
            crop.tick()