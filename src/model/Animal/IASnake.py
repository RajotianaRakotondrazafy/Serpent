import heapq
from collections import deque
from model.Animal.Snake import Snake
from constants.constants import COLS, ROWS
from constants.constants import DIRECTION_HAUT, DIRECTION_BAS, DIRECTION_GAUCHE, DIRECTION_DROITE
class IASnake(Snake):
    def __init__(self):
        super().__init__()
        self.position_initial = [(30, 10), (29, 10), (28, 10), (27, 10)]
        self.body = self.get_position_initial()
    
    def heuristic(self, position_a, position_b):
        return abs(position_a[0] - position_b[0]) + abs(position_a[1] - position_b[1])

    def A_Star(self, start, goal, obstacles):
        pass
        # A* algorithm implementation