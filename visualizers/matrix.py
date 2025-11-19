import pygame
import random
from .base import BaseVisualizer

class MatrixColumn:
    def __init__(self, x, h):
        self.x = x
        self.h = h
        self.y = random.randint(-h, 0)
        self.speed = random.randint(5, 15)
        self.chars = [chr(random.randint(33, 126)) for _ in range(h // 20)]
        self.font = pygame.font.SysFont("Consolas", 16)

    def update(self, speed_mod):
        self.y += self.speed * speed_mod
        if self.y > self.h:
            self.y = random.randint(-self.h, 0)

    def draw(self, screen):
        for i, char in enumerate(self.chars):
            char_y = self.y + i * 20
            if 0 <= char_y <= self.h:
                # Fade out tail
                alpha = 255 - (i * 10)
                if alpha < 0: alpha = 0
                
                # Head is white, tail is green
                color = (0, 255, 0) if i > 0 else (200, 255, 200)
                
                text = self.font.render(char, True, color)
                screen.blit(text, (self.x, char_y))

class MatrixVisualizer(BaseVisualizer):
    def __init__(self, screen):
        super().__init__(screen)
        self.name = "Matrix Rain"
        self.columns = [MatrixColumn(x, self.height) for x in range(0, self.width, 20)]

    def draw(self, audio_data):
        bass = audio_data.get("bass", 0)
        speed_mod = 1 + bass * 2
        
        for col in self.columns:
            col.update(speed_mod)
            col.draw(self.screen)
