import pygame
import numpy as np
from .base import BaseVisualizer

class WaveformVisualizer(BaseVisualizer):
    def __init__(self, screen):
        super().__init__(screen)
        self.name = "Waveform"

    def draw(self, audio_data):
        # We don't have raw waveform history in audio_data yet, 
        # but we can use the spectrum or add raw data to audio_data.
        # For now, let's visualize the spectrum as a line graph as a proxy,
        # or better, let's update AudioEngine to pass raw samples if possible.
        # Since AudioEngine passes 'spectrum', let's make a line graph of the spectrum.
        
        spectrum = audio_data.get("spectrum", [])
        if len(spectrum) == 0: return

        points = []
        num_points = min(len(spectrum), self.width)
        step = len(spectrum) // num_points
        
        for i in range(num_points):
            val = spectrum[i] # Raw spectrum value
            x = i * (self.width / num_points)
            y = self.height / 2 - (val * 1000) # Scale and center
            points.append((x, y))
            
        if len(points) > 1:
            pygame.draw.lines(self.screen, (0, 255, 0), False, points, 2)
