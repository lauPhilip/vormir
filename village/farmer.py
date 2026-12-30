from dataclasses import dataclass
from tasks import Task

@dataclass
class Farmer:
    x: int
    y: int
    task: Task = None
    hunger: int = 0
    tiredness: int = 0
    
    def step_towards(self, target_x, target_y):
        if target_x > self.x:
            self.x += 1
        elif target_x < self.x:
            self.x -= 1
        elif target_y < self.y:
            self.y -= 1
        elif target_y > self.y:
            self.y += 1
            
    def tick(self):
        self.hunger += 5
        self.tiredness += 5