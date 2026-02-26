import random
import time
from constants.constants import GRID_SIZE, SCREEN_SIZE, GRID_WIDTH, GRID_HEIGHT
class Food:
    def __init__(self):
        self.position = self.random_position()
        self.active = False
        self.duration = None
        self.spawn_interval = None
        self.last_spawn_time = time.time() 
        self.spawn_time = None 

    def update(self, snake_body, bricks):
        now = time.time()
        if not self.active and now - self.last_spawn_time >= self.spawn_interval:
            self.spawn(snake_body, bricks)
        if self.active and (now - self.spawn_time) >= self.duration:
            self.despawn()

    def spawn(self, snake_body, bricks): 
        cols = SCREEN_SIZE[0] // GRID_SIZE
        rows = SCREEN_SIZE[1] // GRID_SIZE
        forbidden = set(snake_body) | set(bricks) | {self.position}
        while True:
            position = (random.randint(1, cols - 2), random.randint(1, rows - 2))
            if position not in forbidden:
                self.position = position
                self.active = True
                self.spawn_time = time.time()
                self.last_spawn_time = time.time()
                break
    
    def despawn(self):
        self.position = None
        self.active = False
        self.spawn_time = None

    def time_left(self):
        if self.active and self.duration is not None:
            return max(0, self.duration - (time.time() - self.spawn_time))
        return 0

    def generate_food(self, snake_body, bricks=None):
        self.despawn()
        self.spawn(snake_body, bricks or [])

    def random_position(self):
        return (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))