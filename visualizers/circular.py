import pygame
import numpy as np
import math
from .base import BaseVisualizer

class CircularVisualizer(BaseVisualizer):
    def __init__(self, screen):
        super().__init__(screen)
        self.name = "Circular Wave"

    def draw(self, audio_data):
        spectrum = audio_data.get("spectrum", [])
        if len(spectrum) == 0: return

        center_x, center_y = self.width // 2, self.height // 2
        radius = 100
        
        num_bars = 120
        step = len(spectrum) // num_bars
        
        for i in range(num_bars):
            val = np.mean(spectrum[i*step : (i+1)*step])
            bar_height = val * 300
            bar_height = min(bar_height, 300)
            
            angle = (i / num_bars) * 2 * math.pi
            
            start_x = center_x + math.cos(angle) * radius
            start_y = center_y + math.sin(angle) * radius
            
            end_x = center_x + math.cos(angle) * (radius + bar_height)
            end_y = center_y + math.sin(angle) * (radius + bar_height)
            
            r = max(0, min(255, int(val * 30)))
            g = max(0, min(255, int(100 + val * 10)))
            b = 255
            color = (r, g, b)
            
            pygame.draw.line(self.screen, color, (start_x, start_y), (end_x, end_y), 3)
