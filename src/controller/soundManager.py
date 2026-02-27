import pygame
import random
class SoundManager:
    def __init__(self):
        pygame.mixer.init()
 
        self.music_tracks = [
            'assets/sounds/music_fond_1.mp3',
            'assets/sounds/music_fond_2.mp3',
            'assets/sounds/music_fond_3.wav',
            'assets/sounds/music_fond_4.mp3'
        ]

        self.current_music = None

        self.eat_apple_sound = pygame.mixer.Sound('assets/sounds/eat_apple.ogg')
        self.game_over_sound = pygame.mixer.Sound('assets/sounds/game_over.wav')
        self.sound_levelup  = pygame.mixer.Sound("assets/sounds/level_up.mp3") 
        self.sound_poison   = pygame.mixer.Sound("assets/sounds/poison.wav")
        self.sound_shield   = pygame.mixer.Sound("assets/sounds/shield.wav")
        self.golden_apple_sound = pygame.mixer.Sound('assets/sounds/golden_apple.wav')

        pygame.mixer.music.set_endevent(pygame.USEREVENT + 1)
        self.play_random_music() 
    
    def stop_music(self):
        pygame.mixer.music.stop()

    def play_random_music(self):
        available = [t for t in self.music_tracks if t != self.current_music]
        self.current_music = random.choice(available)
        pygame.mixer.music.load(self.current_music)
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play()

    def play_eat_sound(self):
        self.eat_apple_sound.set_volume(0.7)
        self.eat_apple_sound.play()

    def play_game_over_sound(self):
        self.game_over_sound.set_volume(0.7)
        self.game_over_sound.play()

    def play_level_up_sound(self):
        self.sound_levelup.set_volume(0.7)
        self.sound_levelup.play()

    def play_poison_sound(self):
        self.sound_poison.set_volume(0.7)
        self.sound_poison.play()

    def play_shield_sound(self):
        self.sound_shield.set_volume(0.7)
        self.sound_shield.play()

    def play_golden_apple_sound(self):
        self.golden_apple_sound.set_volume(0.7)
        self.golden_apple_sound.play()
          
        