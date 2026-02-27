import random
from model.Food.Food import Food

class ShieldFood(Food):
    def __init__(self):
        super().__init__()
        self.duration = random.randint(5, 7)
        self.spawn_interval = random.randint(16, 25)
        self.active = False