import pygame

class BaseVisualizer:
    def __init__(self, screen):
        self.screen = screen
        self.name = "Base Visualizer"
        self.width, self.height = screen.get_size()

    def draw(self, audio_data):
        raise NotImplementedError
