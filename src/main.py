import pygame
import time
from view.game_window import GameWindow
from model.Animal.PlayerSnake import PlayerSnake
from model.Food.Apple import Apple
from model.Food.GoldenFood import GoldenFood
from controller.game import Game
from controller.soundManager import SoundManager

def main():
    pygame.init()
    snake = PlayerSnake()
    food  = Apple()
    golden_food = GoldenFood()
    sound = SoundManager()
    window = GameWindow(snake, food, golden_food)
    game = Game(snake, food, golden_food, window.bricks, sound)
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.USEREVENT + 1:
                sound.play_random_music()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and game.isGameOver:
                    snake = PlayerSnake()
                    food  = Apple()
                    golden_food = GoldenFood()
                    sound = SoundManager()
                    window = GameWindow(snake, food, golden_food)
                    game = Game(snake, food, golden_food, window.bricks, sound)

        if not game.isGameOver:
            game.handle_input()
            game.update()
            if game.level_up:
                window.set_bricks(game.bricks)
                window.update(game.level, game.poison_apples, game.shield_food, game.ia_snake)
                window.draw_level_up()
                pygame.display.flip()
                if time.time() - game.level_up_time >= 0.8:
                    game.level_up = False
            else:
                window.update(game.level, game.poison_apples, game.shield_food, game.ia_snake)
        else:
            window.draw_game_over()
            game.sound.stop_music()
            pygame.display.flip()

        clock.tick(game.get_level_speed())
    pygame.quit()

if __name__ == "__main__":
    main()