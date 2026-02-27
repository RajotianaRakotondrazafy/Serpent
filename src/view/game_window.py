import pygame
import random
import time
from constants.constants import COLOR, BORDER, GAP, LETTER_GAP, LETTERS, SCREEN_SIZE, GRID_SIZE
from constants.constants import SCORE_PER_LEVEL, LEVELS
from utils.functions_bricks import generate_bricks

class GameWindow :
    def __init__(self, snake, food, golden_food):
        pygame.display.set_caption("Serpent Game")       
        self.screen = pygame.display.set_mode(SCREEN_SIZE)
        self.snake = snake
        self.food = food
        self.golden_food = golden_food
        self.bricks = generate_bricks(self.snake.body, self.food.position) 

    def update(self, level, poisons, shield_food, ia_snake):
        self.draw_grid()
        self.draw_snake()
        self.draw_snake_ia(ia_snake)
        self.draw_apple()
        self.draw_golden_apple()
        self.draw_bricks()
        self.draw_poisons(poisons)
        self.draw_shield_food(shield_food)
        self.draw_hud(self.snake.score, level)
        pygame.display.flip()

    def draw_grid(self):
        self.screen.fill((0, 0, 0)) 
        for x in range(0, 800, GRID_SIZE):
            pygame.draw.line(self.screen, (50, 50, 50), (x, 0), (x, 600))
        for y in range(0, 600, GRID_SIZE):
            pygame.draw.line(self.screen, (50, 50, 50), (0, y), (800, y))

    def draw_snake(self):
        for i, segment in enumerate(self.snake.body):
            x = segment[0] * GRID_SIZE
            y = segment[1] * GRID_SIZE
            if i == 0:
                pygame.draw.rect(self.screen, (0, 158, 0), pygame.Rect(x, y, GRID_SIZE, GRID_SIZE))
            else:
                pygame.draw.rect(self.screen, (0, 255, 0), pygame.Rect(x, y, GRID_SIZE, GRID_SIZE))

    def draw_apple(self):
        apple_x = self.food.position[0] * GRID_SIZE
        apple_y = self.food.position[1] * GRID_SIZE
        pygame.draw.rect(self.screen, (255, 0, 0), pygame.Rect(apple_x, apple_y, GRID_SIZE, GRID_SIZE))

    def draw_bricks(self):
        for (bx,by) in self.bricks: 
            x = bx * GRID_SIZE
            y = by * GRID_SIZE
            pygame.draw.rect(self.screen, (180, 90, 30), pygame.Rect(x, y, GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(self.screen, (100, 50, 10), pygame.Rect(x, y, GRID_SIZE, GRID_SIZE), 2)
    
    def set_bricks(self, bricks):
        self.bricks = bricks

    def draw_game_over(self):
        words = ["GAME", "OVER"]
        for word_index, word in enumerate(words):
            letter_width =  4 * GRID_SIZE + 3 * GAP
            word_width = len(word) * letter_width + (len(word) - 1) * LETTER_GAP
            start_x = (SCREEN_SIZE[0] - word_width) // 2
            start_y  = SCREEN_SIZE[1] // 2 - GRID_SIZE * 7 + word_index * (5 * GRID_SIZE + GRID_SIZE * 3)
            for letter_index, char in enumerate(word):
                grid = LETTERS.get(char, [])
                offset_x = start_x + letter_index * (letter_width + LETTER_GAP)
                for row, line in enumerate(grid):
                    for col, cell in enumerate(line):
                        if cell:
                            x = offset_x + col * (GRID_SIZE + GAP)
                            y = start_y + row * (GRID_SIZE + GAP)
                            pygame.draw.rect(self.screen, COLOR, pygame.Rect(x, y, GRID_SIZE, GRID_SIZE))
                            pygame.draw.rect(self.screen, BORDER, pygame.Rect(x, y, GRID_SIZE, GRID_SIZE), 1)

    def draw_level_up(self):
        words = ["LEVEL", "UP!"]
        for word_index, word in enumerate(words):
            letter_width =  4 * GRID_SIZE + 3 * GAP
            word_width = len(word) * letter_width + (len(word) - 1) * LETTER_GAP
            start_x = (SCREEN_SIZE[0] - word_width) // 2
            start_y  = SCREEN_SIZE[1] // 2 - GRID_SIZE * 7 + word_index * (5 * GRID_SIZE + GRID_SIZE * 3)
            for letter_index, char in enumerate(word):
                grid = LETTERS.get(char, [])
                offset_x = start_x + letter_index * (letter_width + LETTER_GAP)
                for row, line in enumerate(grid):
                    for col, cell in enumerate(line):
                        if cell:
                            x = offset_x + col * (GRID_SIZE + GAP)
                            y = start_y + row * (GRID_SIZE + GAP)
                            pygame.draw.rect(self.screen, (255, 215, 0), pygame.Rect(x, y, GRID_SIZE, GRID_SIZE))
                            pygame.draw.rect(self.screen, (255, 255, 150), pygame.Rect(x, y, GRID_SIZE, GRID_SIZE), 2)
        pygame.display.flip()   

    def draw_golden_apple(self):
        if not self.golden_food.active:
            return
        apple_x = self.golden_food.position[0] * GRID_SIZE
        apple_y = self.golden_food.position[1] * GRID_SIZE
        time_left = self.golden_food.time_left()
        if time_left < 2 and int(time_left * 4) % 2 == 0:
            color = (255, 50, 50)  
        else:
            color = (255, 215, 0)
        pygame.draw.rect(self.screen, color, pygame.Rect(apple_x, apple_y, GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(self.screen, (255, 255, 150), pygame.Rect(apple_x, apple_y, GRID_SIZE, GRID_SIZE), 2)
    
    def draw_hud(self, score, level):
        font = pygame.font.SysFont("Arial", 18, bold=True)

        # Score à gauche
        score_surf = font.render(f"Score : {score}", True, (255, 255, 255))
        self.screen.blit(score_surf, (10, 10))

        # Niveau à droite
        level_surf = font.render(f"Niveau : {level}", True, (255, 215, 0))
        self.screen.blit(level_surf, (SCREEN_SIZE[0] - 120, 10))

        shield_surf = font.render(f"[S] {self.snake.shield}", True, (0, 150, 255))
        self.screen.blit(shield_surf, (SCREEN_SIZE[0]  - 170, 10))

        # Barre de progression vers le niveau suivant
        self.draw_progress_bar(score, level)
    
    def draw_progress_bar(self, score, level):
        bar_w = 200
        bar_h = 12
        bar_x = SCREEN_SIZE[0] // 2 - bar_w // 2
        bar_y = 10
        # Fond de la barre
        pygame.draw.rect(
            self.screen, 
            (80, 80, 80), 
            pygame.Rect(bar_x, bar_y, bar_w, bar_h), 
            border_radius=6
        )
        # Fonds dorrés pour la progression
        progress = (score % SCORE_PER_LEVEL) / SCORE_PER_LEVEL
        pygame.draw.rect(
            self.screen, 
            (255, 215, 0),
            pygame.Rect(bar_x, bar_y, int(bar_w * progress), bar_h), 
            border_radius=6
        )
        # Bordure
        pygame.draw.rect(
            self.screen, 
            (255, 255, 255), 
            pygame.Rect(bar_x, bar_y, bar_w, bar_h), 
            1, 
            border_radius=6
        )
    
    def draw_snake_ia(self, ia_snake):
        if ia_snake.is_die:
            return
        for i, segment in enumerate(ia_snake.body):
            x = segment[0] * GRID_SIZE
            y = segment[1] * GRID_SIZE
            color = (255, 100, 0) if i == 0 else (200, 70, 0)  # orange
            pygame.draw.rect(self.screen, color, pygame.Rect(x, y, GRID_SIZE, GRID_SIZE))

    def draw_poisons(self, poisons):
        for poison in poisons:
            if not poison.active:
                continue
            x = poison.position[0] * GRID_SIZE
            y = poison.position[1] * GRID_SIZE

            time_left = poison.time_left()
            if time_left < 2 and int(time_left * 4) % 2 == 0:
                color = (255, 255, 255)
            else:
                color = (128, 0, 128)

            pygame.draw.rect(self.screen, color, pygame.Rect(x, y, GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(self.screen, (200, 100, 200), pygame.Rect(x, y, GRID_SIZE, GRID_SIZE), 2)

    def draw_shield_food(self, shield_food):
        if not shield_food.active:
            return

        x = shield_food.position[0] * GRID_SIZE
        y = shield_food.position[1] * GRID_SIZE

        time_left = shield_food.time_left()
        if time_left < 2 and int(time_left * 4) % 2 == 0:
            color = (255, 255, 255)
        else:
            color = (0, 150, 255)    

        pygame.draw.rect(self.screen, color, pygame.Rect(x, y, GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(self.screen, (150, 220, 255), pygame.Rect(x, y, GRID_SIZE, GRID_SIZE), 2)           