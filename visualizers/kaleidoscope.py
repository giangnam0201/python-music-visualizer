import pygame
import math
import numpy as np
from .base import BaseVisualizer

class KaleidoscopeVisualizer(BaseVisualizer):
    def __init__(self, screen):
        super().__init__(screen)
        self.name = "Kaleidoscope"
        self.rotation = 0

    def draw(self, audio_data):
        spectrum = audio_data.get("spectrum", [])
        if len(spectrum) == 0: return
        
        bass = audio_data.get("bass", 0)
        self.rotation += 0.01 + bass * 0.05
        
        center_x, center_y = self.width // 2, self.height // 2
        num_segments = 8
        
        # Create a surface for one segment
        segment_angle = 2 * math.pi / num_segments
        
        # Draw patterns
        for i in range(20):
            val = spectrum[i*2]
            radius = 50 + i * 15
            x = center_x + math.cos(self.rotation + i) * radius
            y = center_y + math.sin(self.rotation + i) * radius
            
            r = max(0, min(255, int(val * 20) % 255))
            g = max(0, min(255, int(val * 50) % 255))
            b = 255
            color = (r, g, b)
            
            # Draw mirrored points
            for s in range(num_segments):
                angle = s * segment_angle
                
                # Rotate point around center
                # Simple symmetry: just draw circles for now, true kaleidoscope needs texture mapping or complex polygon mirroring
                # Let's do radial symmetry of lines
                
                x1 = center_x + math.cos(angle + self.rotation) * radius
                y1 = center_y + math.sin(angle + self.rotation) * radius
                
                x2 = center_x + math.cos(angle - self.rotation) * radius
                y2 = center_y + math.sin(angle - self.rotation) * radius
                
                pygame.draw.circle(self.screen, color, (int(x1), int(y1)), int(val * 5))
                pygame.draw.circle(self.screen, color, (int(x2), int(y2)), int(val * 5))
                
                # Connect them
                if i > 0:
                    prev_radius = 50 + (i-1) * 15
                    px1 = center_x + math.cos(angle + self.rotation) * prev_radius
                    py1 = center_y + math.sin(angle + self.rotation) * prev_radius
                    pygame.draw.line(self.screen, color, (x1, y1), (px1, py1), 2)

