import pygame
from world import World

TILE = 64
GRASS = (106, 153, 78)
GRASS_DARK = (96, 143, 70)
SOIL = (121, 85, 61)
FARMER = (255, 0, 255)

COLORS = {
    "planted": (140, 190, 80),
    "growing": (167, 201, 87),    # light green
    "ripe": (233, 196, 106),      # gold
}

HEIGHTS = {
    "planted": 8,
    "growing": 24,
    "ripe": 40}

def load_sprite(path):
    image = pygame.image.load(path)
    return pygame.transform.scale(image, (TILE,TILE))

def draw_farmer(screen, farmer):
    centre_x = farmer.x * TILE + ( TILE // 2)
    centre_y = farmer.y * TILE + ( TILE // 2)
    pygame.draw.circle(screen, FARMER, (centre_x, centre_y,), 18)

def draw_wheat(screen, left, top, stage):
    height = HEIGHTS[stage]
    color = COLORS[stage]
    middle = left + TILE // 2
    bottom = top + TILE - 8
    for offset in (-8, 0, 8):
        pygame.draw.line(screen, color, (middle + offset, bottom), (middle + offset, bottom - height), 6)

def draw(screen, world, grass):
    for y in range(world.height):
        for x in range(world.width):
            if (x, y) in world.crops:
                crop = world.crops[x,y]
                color = SOIL
            elif (x + y) % 2 == 0:
                color = GRASS
            else:
                color = GRASS_DARK
            left = x * TILE
            top = y * TILE
            pygame.draw.rect(screen, color, (left, top, TILE, TILE))
            if (x, y) in world.crops:
                draw_wheat(screen, left, top, stage=crop.stage)
            else:
                screen.blit(grass, (x*TILE,y*TILE))
    draw_farmer(screen, farmer=world.farmer)

def main():
    world = World(width=10, height=10)
    world.plant(2, 1)
    world.plant(3, 2)

    pygame.init()
    screen = pygame.display.set_mode((world.width * TILE, world.height * TILE))
    pygame.display.set_caption("Vormir")
    grass = load_sprite("assets/sprites/tiles/grass_a.png")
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
        draw(screen, world, grass)
        pygame.display.flip()

    pygame.quit()

main()