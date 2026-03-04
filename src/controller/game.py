import pygame
import time
import random
from collections import deque
from constants.constants import DIRECTION_DROITE, DIRECTION_GAUCHE, DIRECTION_HAUT, DIRECTION_BAS, SCREEN_SIZE, GRID_SIZE
from constants.constants import LEVELS, SCORE_PER_LEVEL
from model.Food.PoisonApple import PoisonApple
from utils.functions_bricks import generate_bricks
from model.Food.ShieldFood import ShieldFood
from model.Animal.IASnake import IASnake
class Game:
    def __init__(self, snake, food, golden_food, bricks=None, sound= None):
        poison_count = random.randint(1, 15) 
        self.snake = snake
        self.food = food
        self.golden_food = golden_food
        self.bricks = bricks if bricks else []
        self.isGameOver = False
        self.level_up = False
        self.level = 1
        self.level_up_time = None
        self.direction_queue = deque(maxlen=2)
        self.poison_apples = [PoisonApple() for _ in range(poison_count)]
        self.shield_food = ShieldFood()
        self.sound = sound
        self.ia_snake = IASnake()

    def update(self):
        if not self.isGameOver:
            # Player Snake
            if self.direction_queue:
                next_direction = self.direction_queue.popleft()
                self.snake.change_direction(next_direction)

            previous_body = self.snake.body.copy()
            self.snake.move()
            
            # IA Snake
            self.ia_snake.choose_direction(self.food.position, self.bricks, self.snake.body)
            self.ia_snake.move()
            
            if self.check_wall_collision():
                if self.snake.use_shield():
                    self._apply_shield_effect_wall()
                else:
                    self.level_up = False
                    self.isGameOver = True
                    self.sound.play_game_over_sound()
                    return

            elif self.check_self_collision():
                if self.snake.use_shield():
                    self._apply_shield_effect_brick(previous_body)
                else:
                    self.level_up = False
                    self.isGameOver = True
                    self.sound.play_game_over_sound()
                    return
            
            elif self.check_brick_collision():
                if self.snake.use_shield():
                    self.snake.is_traversing = True
                else:
                    self.level_up = False
                    self.isGameOver = True
                    self.sound.play_game_over_sound()
                    return

            if self.snake.is_traversing and not self.check_brick_collision():
                self.snake.is_traversing = False

            if self.eat_apple():
                self.snake.grow()
                self.snake.set_score(self.snake.score + 1)
                self.food.generate_food(self.snake.body, self.bricks)
                self.sound.play_eat_sound()
            if self.ia_eat_apple():
                self.ia_snake.grow()
                self.snake.set_score(self.snake.score - 1)
                self.food.generate_food(self.snake.body, self.bricks)
            
            if self.eat_golden_apple():
                self.sound.play_golden_apple_sound()
                self.snake.grow()
                self.snake.set_score(self.snake.score + 5)
                self.golden_food.generate_food(self.snake.body, self.bricks)

            if self.eat_shield_food():
                self.sound.play_shield_sound()
                self.snake.add_shield()
                self.shield_food.generate_food(self.snake.body, self.bricks)

            for poison in self.poison_apples:
                if self.eat_poison_apple(poison):
                    self.sound.play_poison_sound()
                    poison.generate_food(self.snake.body, self.bricks)
                    self.snake.shrink()
                    self.snake.set_score(self.snake.score - 3)
                    if self.snake.is_die:
                        self.level_up = False
                        self.isGameOver = True
                        self.sound.play_game_over_sound()
                        return
                
            self.golden_food.update(self.snake.body, self.bricks)
            self.shield_food.update(self.snake.body, self.bricks)
            for poison in self.poison_apples:
                poison.update(self.snake.body, self.bricks)

            self.check_level_up()
            

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] and self.snake.direction != DIRECTION_BAS:
            self.direction_queue.append(DIRECTION_HAUT)
        elif keys[pygame.K_DOWN] and self.snake.direction != DIRECTION_HAUT:
            self.direction_queue.append(DIRECTION_BAS)
        elif keys[pygame.K_LEFT] and self.snake.direction != DIRECTION_DROITE:
            self.direction_queue.append(DIRECTION_GAUCHE)
        elif keys[pygame.K_RIGHT] and self.snake.direction != DIRECTION_GAUCHE:
            self.direction_queue.append(DIRECTION_DROITE)

    def check_wall_collision(self):
        head_x, head_y = self.snake.body[0]
        return head_x < 0 or head_x >= SCREEN_SIZE[0] // 20 - 1 or head_y < 0 or head_y >= SCREEN_SIZE[1] // 20 - 1 or (head_x, head_y) in self.snake.body[1:]

    def check_self_collision(self):
        head_x, head_y = self.snake.body[0]
        return (head_x, head_y) in self.snake.body[1:]

    def check_brick_collision(self):
        if self.snake.is_traversing:
            return False
        head_x, head_y = self.snake.body[0]
        return (head_x, head_y) in self.bricks

    def eat_shield_food(self):
        if self.shield_food.active:
            head_x, head_y = self.snake.body[0]
            return (head_x, head_y) == self.shield_food.position
    
    
    def _apply_shield_effect_wall(self):
        head_x, head_y = self.snake.body[0]
        grid_width = SCREEN_SIZE[0] // GRID_SIZE
        grid_height = SCREEN_SIZE[1] // GRID_SIZE
        
        # Déterminer la position opposée selon le coin/mur touché
        if head_x < 0:
            new_x = grid_width - 2 # Mur gauche → téléporter à droite
        elif head_x >= grid_width - 1:
            new_x = 1 # Mur droite → téléporter à gauche
        else:
            new_x = head_x
        
        if head_y < 0:
            new_y = grid_height - 2 # Mur haut → téléporter en bas
        elif head_y >= grid_height - 1:
            new_y = 1 # Mur bas → téléporter en haut
        else:
            new_y = head_y
        
        # Téléporter le serpent entier à la nouvelle position
        offset_x = new_x - head_x
        offset_y = new_y - head_y
        self.snake.body = [
            (segment[0] + offset_x, segment[1] + offset_y)
            for segment in self.snake.body
        ]

    def eat_apple(self):
        head_x, head_y = self.snake.body[0]
        return (head_x, head_y) == self.food.position
    
    def ia_eat_apple(self):
        head_x, head_y = self.ia_snake.body[0]
        return (head_x, head_y) == self.food.position
    
    def check_level_up(self):
        new_level = self.snake.score // SCORE_PER_LEVEL + 1
        new_level = min(new_level, max(LEVELS.keys()))
        if new_level > self.level:
            self.level = new_level
            self.level_up = True
            self.sound.play_level_up_sound()
            self.level_up_time = time.time()
            self.regenerate_bricks_for_level()
    
    def get_level_speed(self):
        return LEVELS[self.level]["speed"]

    def regenerate_bricks_for_level(self):
        brick_count = LEVELS[self.level]["bricks"]
        self.bricks = generate_bricks(self.snake.body, self.food.position, count=brick_count)
    
    def eat_golden_apple(self):
        if not self.golden_food.active:
            return False
        head_x, head_y = self.snake.body[0]
        return (head_x, head_y) == self.golden_food.position

    def eat_poison_apple(self, poison):
        return poison.active and self.snake.body[0] == poison.position
            
        