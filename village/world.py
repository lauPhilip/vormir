from dataclasses import dataclass, field
from crops import Wheat
from farmer import Farmer
from tasks import Task
from decisions import choose_action

def distance(a,b):
    across = abs(a[0]-b[0]) 
    down = abs(a[1]-b[1])
    return across + down

def starting_farmer():
    return Farmer(0,0)

COST_OF_MEAL = 1
SLEEP_TIME = 5

@dataclass
class World:
    width: int
    height: int
    crops: dict = field(default_factory=dict)
    soil: set = field(default_factory=set)
    farmer: Farmer = field(default_factory=starting_farmer)
    food: int = 0
    
    def plant(self, x, y):
        self.crops[(x,y)] = Wheat(growth_time=3)
    
    def add_soil(self, x,y):
        self.soil.add((x,y))
        
    def tick(self):
        for crop in self.crops.values():
            crop.tick()
        self.farmer.tick()
        if self.farmer.task is None:
            action = choose_action(self.farmer, self)
            self.farmer.action = action
            if action == "eat":
                self.food -= COST_OF_MEAL
                self.farmer.eat()
            if action == "sleep":
                self.farmer.task = Task(kind="sleep",target=(self.farmer.x,self.farmer.y), work_left=SLEEP_TIME)
            if action == "harvest":
                target = self.nearest_ripe_wheat(self.farmer.x, self.farmer.y)
                self.farmer.task = Task(kind="harvest", target=target,work_left=2)      
        task = self.farmer.task
        if task is not None:
            if task.target == (self.farmer.x, self.farmer.y):
                task.work()
                if task.is_done:
                    if task.kind == "harvest":
                        self.harvest(task.target[0],task.target[1])
                    if task.kind == "sleep":
                        self.farmer.rest()
                    self.farmer.task = None
                    
            else:    
                self.farmer.step_towards(task.target[0],task.target[1])
        
    def nearest_ripe_wheat(self, x, y):
        ripe = []
        for position, crop in self.crops.items():
            if crop.stage == "ripe":
                ripe.append(position)
            
        if len(ripe) == 0:
            return None
        
        def steps_away(position):
            return distance(position, (x, y))
        
        return min(ripe, key=steps_away)
    
    def harvest(self, x, y):
        crop = self.crops[x,y]
        if crop.stage == "ripe":
            self.food += 5
            del self.crops[x,y]