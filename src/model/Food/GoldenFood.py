import random
from model.Food.Food import Food
class GoldenFood(Food):
    def __init__(self):
        super().__init__()
        self.duration = 5  # disparaît après 5s
        self.spawn_interval = random.randint(5, 15)  # apparaît toutes les 5-15s
        self.active = False