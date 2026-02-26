import random
from model.Food import Food

class ShieldFood(Food):
    def __init__(self):
        super().__init__()
        self.duration = random.randint(5, 10)
        self.spawn_interval = random.randint(10, 25)
        self.active = False