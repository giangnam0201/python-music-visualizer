import pygame
import math
from .base import BaseVisualizer

class TunnelVisualizer(BaseVisualizer):
    def __init__(self, screen):
        super().__init__(screen)
        self.name = "Tunnel"
        self.offset = 0

    def draw(self, audio_data):
        bass = audio_data.get("bass", 0)
        self.offset += 5 + bass * 20
        
        center_x, center_y = self.width // 2, self.height // 2
        max_radius = math.sqrt(center_x**2 + center_y**2)
        
        # Draw concentric circles
        for r in range(0, int(max_radius), 20):
            radius = (r + self.offset) % int(max_radius)
            
            # Color based on radius and bass
            val = (radius / max_radius) * 255
            
            r_val = max(0, min(255, int(val + bass * 100)))
            g_val = max(0, min(255, int(255 - val)))
            b_val = max(0, min(255, int(bass * 255)))
            
            thickness = int(2 + bass * 5)
            pygame.draw.circle(self.screen, (r_val, g_val, b_val), (center_x, center_y), int(radius), thickness)
