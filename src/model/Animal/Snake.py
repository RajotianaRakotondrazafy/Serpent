from constants.constants import DIRECTION_DROITE
class Snake:
    def __init__(self):
        self.body = self.get_position_initial()  
        self.direction = DIRECTION_DROITE  
        self.score = 0 
        self.is_die = False
        self.shield = 0
        self.is_traversing = False

    def add_shield(self):
        self.shield += 1

    def use_shield(self):
        if self.shield > 0:
            self.shield -= 1
            return True
        return False

    def move(self):
        head_x, head_y = self.body[0]
        direction_x, direction_y = self.direction
        new_head = (head_x + direction_x, head_y + direction_y)
        self.body.insert(0, new_head)
        self.body.pop()  # enlever la queue

    def change_direction(self, new_direction):
        self.direction = new_direction

    def get_position_initial(self):
        return [(10, 10), (9, 10), (8, 10), (7, 10)] # 4 carrés : 1 tête + 3 corps

    def grow(self):
        tail_x, tail_y = self.body[-1]
        direction_x, direction_y = self.direction
        new_tail = (tail_x - direction_x, tail_y - direction_y)
        self.body.append(new_tail)  # ajouter un segment à la queue

    def reset(self):
        self.body = [(10, 10), (9, 10), (8, 10), (7, 10)]
        self.direction = (1, 0)

    def set_score(self, score):
        if score < 0:
            score = 0
        self.score = score

    def shrink(self):
        if len(self.body) <= 1:
            self.die()
        elif len(self.body) == 2:
            self.body.pop()
            self.die()
        else:
            self.body.pop()
            self.body.pop()
    
    def die(self):
        if len(self.body) <= 1 :
            self.is_die = True; 
