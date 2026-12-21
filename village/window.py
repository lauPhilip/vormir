import pygame
from world import World

TILE = 64
GRASS = (106, 153, 78)
GRASS_DARK = (96, 143, 70)

COLORS = {
    "planted": (121, 85, 61),     # brown soil
    "growing": (167, 201, 87),    # light green
    "ripe": (233, 196, 106),      # gold
}

def draw(screen, world):
    for y in range(world.height):
        for x in range(world.width):
            if (x, y) in world.crops:
                crop = world.crops[x,y]
                color = COLORS[crop.stage]
            else:
                if (x + y) % 2 == 0:
                    color = GRASS
                else:
                    color = GRASS_DARK
            left = x * TILE
            top = y * TILE
            pygame.draw.rect(screen, color, (left, top, TILE, TILE))

def main():
    world = World(width=10, height=10)
    world.plant(2, 1)
    world.plant(3, 2)

    pygame.init()
    screen = pygame.display.set_mode((world.width * TILE, world.height * TILE))
    pygame.display.set_caption("Vormir")
    clock = pygame.time.Clock()
    waited = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        waited += clock.tick(60)    # milliseconds since the last frame
        if waited >= 1000:          # once a second, a day passes
            world.tick()
            waited = 0

        screen.fill((40, 54, 24))
        draw(screen, world)
        pygame.display.flip()

    pygame.quit()

main()