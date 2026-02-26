import random
from constants.constants import GRID_SIZE
from constants.constants import SCREEN_SIZE

def generate_bricks(serpent_start, apple_start, margin=2, count=10):
    cols = SCREEN_SIZE[0] // GRID_SIZE
    rows = SCREEN_SIZE[1] // GRID_SIZE
    bricks = set()
    serpent = set(serpent_start)
    apple = set([apple_start])
    serpent_rows = set(segment[1] for segment in serpent_start) if serpent_start else set()
    while len(bricks) < count:
        x = random.randint(margin, cols - margin - 1)
        y = random.randint(margin, rows - margin - 1)
        position_brick = (x, y)
        if position_brick not in serpent and position_brick not in bricks and position_brick not in apple and y not in serpent_rows:
            bricks.add(position_brick)
    return list(bricks)
