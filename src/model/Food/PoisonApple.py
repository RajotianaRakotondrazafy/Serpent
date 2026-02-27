import random
from model.Food.Food import Food
class PoisonApple(Food):
    def __init__(self):
        super().__init__()
        self.duration = 7 
        self.spawn_interval = random.randint(10, 20)  # apparaît toutes les 10-20s
        self.active = False