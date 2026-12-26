from dataclasses import dataclass

@dataclass
class Farmer:
    x: int
    y: int
    
    def step_towards(self, target_x, target_y):
        if target_x > self.x:
            self.x += 1
        elif target_x < self.x:
            self.x -= 1
        elif target_y < self.y:
            self.y -= 1
        elif target_y > self.y:
            self.y += 1