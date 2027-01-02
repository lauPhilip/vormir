from dataclasses import dataclass
from tasks import Task

MEAL = 30
MAX_VALUE = 100

@dataclass
class Farmer:
    x: int
    y: int
    task: Task = None
    hunger: int = 0
    tiredness: int = 0
    action: str = ""
    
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
        if self.hunger > MAX_VALUE:
            self.hunger = MAX_VALUE
        if self.tiredness > MAX_VALUE:
            self.tiredness = MAX_VALUE
    
    def eat(self):
        self.hunger -= MEAL
        if 0 > self.hunger:
            self.hunger = 0
            
    def rest(self):
        self.tiredness = 0