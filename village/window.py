import pygame
from world import World

TILE = 64
SCALE = 4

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
            "sleep": load_sprite(FARMER_PATH + "sleep.png")
        },
        "item_wheat": load_sprite(SPRITES + "items/item_wheat.png"),
    }

def load_sprite(path):
    image = pygame.image.load(path)
    width = image.get_width() * SCALE
    height = image.get_height() * SCALE
    return pygame.transform.scale(image, (width,height))

def draw_farmer(screen, farmer, sprite):
    picture = sprite["farmer"]["down"]
    if farmer.task is not None and farmer.task.kind == "sleep":
        picture = sprite["farmer"]["sleep"]
    extra_width = picture.get_width() - TILE
    extra_height = picture.get_height() - TILE
    left = farmer.x * TILE - extra_width // 2
    top = (farmer.y * TILE - extra_height // 2) - 5
    screen.blit(picture, (left,top))

def draw(screen, world, sprite):
    for y in range(world.height):
        for x in range(world.width):
            left = x * TILE
            top = y * TILE
            if (x, y) in world.crops:
                crop = world.crops[x,y]
                screen.blit(sprite["soil"], (left,top))
                screen.blit(sprite["wheat"][crop.stage],(left,top))
            else:
                screen.blit(sprite["grass"], (x*TILE,y*TILE))
    draw_farmer(screen, world.farmer, sprite)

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
            print("action:",world.farmer.action, " " + "food store:", world.food)
            waited = 0

        screen.fill((40, 54, 24))
        draw(screen, world, sprite)
        pygame.display.flip()

    pygame.quit()

main()