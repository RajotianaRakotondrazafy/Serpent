from model.Animal.Snake import Snake
class PlayerSnake(Snake):
    def __init__(self):
        super().__init__()
        self.position_initial = [(10, 10), (9, 10), (8, 10), (7, 10)]
        self.body = self.get_position_initial()