import pygame
import math
from .base import BaseVisualizer

class GridVisualizer(BaseVisualizer):
    def __init__(self, screen):
        super().__init__(screen)
        self.name = "Retro Grid"
        self.offset = 0

    def draw(self, audio_data):
        bass = audio_data.get("bass", 0)
        
        # Move grid forward
        speed = 2 + bass * 10
        self.offset = (self.offset + speed) % 50
        
        # Draw background (Sky)
        # Gradient from dark purple to black
        for y in range(self.height // 2):
            color_val = int(map_range(y, 0, self.height // 2, 0, 50))
            pygame.draw.line(self.screen, (color_val, 0, color_val + 20), (0, y), (self.width, y))

        perspective_center_x = self.width // 2
        perspective_center_y = self.height // 2
        horizon_y = self.height // 2
        
        # Draw Sun
        sun_radius = 80 + int(bass * 10)
        pygame.draw.circle(self.screen, (255, 0, 100), (perspective_center_x, horizon_y - 50), sun_radius)
        pygame.draw.circle(self.screen, (255, 200, 0), (perspective_center_x, horizon_y - 50), sun_radius - 10)
        
        # Sun bands (retro style)
        for i in range(5):
            y = horizon_y - 50 - sun_radius + 20 + i * 25
            h = 10
            if y < horizon_y - 50 + sun_radius:
                 pygame.draw.rect(self.screen, (color_val, 0, color_val + 20), (perspective_center_x - sun_radius, y, sun_radius * 2, h))

        # Draw floor grid
        # Vertical lines fanning out
        for i in range(-20, 21):
            x_start = perspective_center_x + i * 50
            # Parallax/Perspective effect
            x_end = perspective_center_x + i * 200 
            
            color = (0, 255, 255)
            pygame.draw.line(self.screen, color, (x_start, horizon_y), (x_end, self.height), 1)
            
        # Horizontal lines moving down
        # Non-linear spacing for perspective
        for i in range(20):
            # Exponential spacing
            dist = 10 * (1.5 ** i)
            y = horizon_y + dist + self.offset
            y = (y - horizon_y) % (self.height - horizon_y) + horizon_y
            
            if y < self.height:
                pygame.draw.line(self.screen, (255, 0, 255), (0, y), (self.width, y), 1)

def map_range(value, start1, stop1, start2, stop2):
    return start2 + (stop2 - start2) * ((value - start1) / (stop1 - start1))
