from dataclasses import dataclass

@dataclass
class Wheat:
    growth_time: int
    age: int = 0
    
    def tick(self):
        self.age += 1
    
    @property
    def stage(self):
        if self.age == 0:
            return "planted"
        if self.age >= self.growth_time:
            return "ripe"
        return "growing"
        
        
           
    