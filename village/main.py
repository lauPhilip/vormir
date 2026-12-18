import time
from render import render
from world import World

world = World(width=10, height=5)
world.plant(2,1)
world.plant(3,2)

for day in range(6):
    print(f"Day {day}")
    if day == 1:
        world.plant(4,2)
    print(render(world))
    print()
    world.tick()
    time.sleep(1)