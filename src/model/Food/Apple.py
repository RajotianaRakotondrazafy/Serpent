import random
from model.Food.Food import Food

class Apple(Food):
    def __init__(self):
        super().__init__() 
        self.spawn_interval = random.randint(5, 15)
        self.active = False