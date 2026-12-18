from world import World

SYMBOLS = {
    "planted":",",
    "growing": "i",
    "ripe": "W"
}

def render(world):
    lines = []
    for y in range(world.height):
        line = ""
        for x in range(world.width):
            if (x,y) in world.crops:
                crop = world.crops[x,y]
                symbol = SYMBOLS[crop.stage] 
                line += symbol
            else:
                line += "."
        lines.append(line)
    return "\n".join(lines)
    