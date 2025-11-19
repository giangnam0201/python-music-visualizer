import pygame
import random
from .base import BaseVisualizer

class Star:
    def __init__(self, w, h):
        self.w = w
        self.h = h
        self.reset()

    def reset(self):
        self.x = random.randint(-self.w, self.w)
        self.y = random.randint(-self.h, self.h)
        self.z = random.randint(100, 1000)
        self.pz = self.z

    def update(self, speed):
        self.z -= speed
        if self.z < 1:
            self.reset()
            self.z = 1000
            self.pz = self.z

    def draw(self, screen, w, h):
        cx, cy = w // 2, h // 2
        
        sx = int(map_range(self.x / self.z, 0, 1, 0, w)) + cx
        sy = int(map_range(self.y / self.z, 0, 1, 0, h)) + cy
        
        r = int(map_range(self.z, 0, 1000, 8, 0))
        
        # Previous position for trails
        # psx = int(map_range(self.x / self.pz, 0, 1, 0, w)) + cx
        # psy = int(map_range(self.y / self.pz, 0, 1, 0, h)) + cy
        
        self.pz = self.z
        
        if 0 <= sx < w and 0 <= sy < h:
            pygame.draw.circle(screen, (255, 255, 255), (sx, sy), r)

def map_range(value, start1, stop1, start2, stop2):
    return start2 + (stop2 - start2) * ((value - start1) / (stop1 - start1))

class StarfieldVisualizer(BaseVisualizer):
    def __init__(self, screen):
        super().__init__(screen)
        self.name = "Warp Speed"
        self.stars = [Star(self.width, self.height) for _ in range(400)]

    def draw(self, audio_data):
        bass = audio_data.get("bass", 0)
        speed = 10 + bass * 50
        
        for star in self.stars:
            star.update(speed)
            star.draw(self.screen, self.width, self.height)
