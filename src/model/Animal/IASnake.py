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
        open_set = []
        heapq.heappush(open_set, (0, start))
        came_from = {}
        g_score = {start: 0}
        f_score = {start: self.heuristic(start, goal)}
        while open_set:
            _, current = heapq.heappop(open_set)
            if current == goal:
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.reverse()
                print(path)
                return path
            
            for neighbor in self.get_neighbors(current, obstacles):
                tentative_g_score = g_score[current] + 1
                if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor]   = tentative_g_score
                    f_score[neighbor]   = tentative_g_score + self.heuristic(neighbor, goal)  # f = g + h
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))

        return [] 
    
    def get_neighbors(self, position, obstacles):
        neighbors = []
        for direction in [DIRECTION_HAUT, DIRECTION_BAS, DIRECTION_GAUCHE, DIRECTION_DROITE]:
            new_pos = (position[0] + direction[0], position[1] + direction[1])
            if 0 <= new_pos[0] < COLS and 0 <= new_pos[1] < ROWS and new_pos not in obstacles:
                neighbors.append(new_pos)
        return neighbors
    
    def choose_direction(self, food_position, bricks, player_body):
        obstacles = (
            set(bricks) |
            set(player_body) |
            set(self.body[1:-1])
        )
        
        head = self.body[0]
        path_to_food = self.A_Star(head, food_position, obstacles)
        if path_to_food:
            next_pos = path_to_food[0]
            simulate_body = [next_pos] + self.body[:-1]
            simulated_obstacles  = (
                set(bricks) |
                set(player_body) |
                set(simulate_body[1:-1])         
            )
            tail = simulate_body[-1]
            if self.can_reach_tail_from(next_pos, tail, simulated_obstacles):
                self.change_direction((next_pos[0] - head[0], next_pos[1] - head[1]))
                return
                
        self._follow_tail(obstacles)
               
    def can_reach_tail_from(self, start, tail, obstacles):
        visited = {start}
        queue = deque([start])
        while queue:
            current = queue.popleft()
            if current == tail:
                return True
            visited.add(current)
            for neighbor in self.get_neighbors(current, obstacles):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return False
    
    def _follow_tail(self, obstacles):
        head = self.body[0]
        tail = self.body[-1]
        path_to_tail = self.A_Star(head, tail, obstacles)
        if path_to_tail:
            next_pos = path_to_tail[0]
            self.change_direction((next_pos[0] - head[0], next_pos[1] - head[1]))
        else:
            for direction in [DIRECTION_HAUT, DIRECTION_BAS, DIRECTION_GAUCHE, DIRECTION_DROITE]:
                next_pos = (head[0] + direction[0], head[1] + direction[1])
                if (0 <= next_pos[0] < COLS and
                    0 <= next_pos[1] < ROWS and
                    next_pos not in obstacles):
                    self.change_direction(direction)
                    return