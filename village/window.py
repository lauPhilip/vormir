import pygame
from world import World

TILE = 64
GRASS = (106, 153, 78)
GRASS_DARK = (96, 143, 70)
SOIL = (121, 85, 61)

COLORS = {
    "planted": (140, 190, 80),
    "growing": (167, 201, 87),    # light green
    "ripe": (233, 196, 106),      # gold
}

HEIGHTS = {
    "planted": 8,
    "growing": 24,
    "ripe": 40}

SPRITES = "assets/sprites/"
FARMER_PATH = SPRITES + "villagers_by_region/forest/villager_forest_farmer_m_"

def load_sprites():
    return {
        "grass": load_sprite(SPRITES + "tiles/grass_a.png"),
        "soil": load_sprite(SPRITES + "tiles/soil.png"),
        "wheat": {
            "planted": load_sprite(SPRITES + "crops/wheat_stage1.png"),
            "growing": load_sprite(SPRITES + "crops/wheat_stage2.png"),
            "ripe": load_sprite(SPRITES + "crops/wheat_stage3.png"),
        },
        "farmer": {
            "down": load_sprite(FARMER_PATH + "down_idle.png"),
            "up": load_sprite(FARMER_PATH + "up_idle.png"),
            "left": load_sprite(FARMER_PATH + "left_idle.png"),
            "right": load_sprite(FARMER_PATH + "right_idle.png"),
        },
        "item_wheat": load_sprite(SPRITES + "items/item_wheat.png"),
    }

def load_sprite(path):
    image = pygame.image.load(path)
    return pygame.transform.scale(image, (TILE,TILE))

def draw_farmer(screen, farmer):
    centre_x = farmer.x * TILE + ( TILE // 2)
    centre_y = farmer.y * TILE + ( TILE // 2)
    pygame.draw.circle(screen, (255,0,255), (centre_x, centre_y,), 18)

def draw_wheat(screen, left, top, stage):
    height = HEIGHTS[stage]
    color = COLORS[stage]
    middle = left + TILE // 2
    bottom = top + TILE - 8
    for offset in (-8, 0, 8):
        pygame.draw.line(screen, color, (middle + offset, bottom), (middle + offset, bottom - height), 6)

def draw(screen, world, sprite):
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
                screen.blit(sprite["soil"], (left,top))
                screen.blit(sprite["wheat"][crop.stage],(left,top))
            else:
                screen.blit(sprite["grass"], (x*TILE,y*TILE))
    draw_farmer(screen, farmer=world.farmer)

def main():
    world = World(width=10, height=10)
    world.plant(2, 1)
    world.plant(3, 2)

    pygame.init()
    screen = pygame.display.set_mode((world.width * TILE, world.height * TILE))
    pygame.display.set_caption("Vormir")
    sprite = load_sprites()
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
        draw(screen, world, sprite)
        pygame.display.flip()

    pygame.quit()

main()