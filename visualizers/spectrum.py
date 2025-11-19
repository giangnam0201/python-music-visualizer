import pygame
import numpy as np
from .base import BaseVisualizer

class SpectrumVisualizer(BaseVisualizer):
    def __init__(self, screen):
        super().__init__(screen)
        self.name = "Spectrum Bars"

    def draw(self, audio_data):
        spectrum = audio_data.get("spectrum", [])
        if len(spectrum) == 0: return

        # Draw bars
        num_bars = 100
        bar_width = self.width / num_bars
        
        # Resample spectrum to num_bars
        step = len(spectrum) // num_bars
        for i in range(num_bars):
            val = np.mean(spectrum[i*step : (i+1)*step])
            bar_height = val * 500 # Scale
            bar_height = min(bar_height, self.height)
            
            r = max(0, min(255, int(val * 20)))
            g = max(0, min(255, int(255 - val * 10)))
            b = 255
            color = (r, g, b)
            
            pygame.draw.rect(
                self.screen,
                color,
                (i * bar_width, self.height - bar_height, bar_width - 2, bar_height)
            )
