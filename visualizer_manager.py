import pygame
from visualizers.base import BaseVisualizer

class VisualizerManager:
    def __init__(self, screen):
        self.screen = screen
        self.visualizers = []
        self.current_index = 0
        
        # Register visualizers here
        from visualizers.spectrum import SpectrumVisualizer
        from visualizers.circular import CircularVisualizer
        from visualizers.waveform import WaveformVisualizer
        from visualizers.particles import ParticlesVisualizer
        from visualizers.grid import GridVisualizer
        from visualizers.kaleidoscope import KaleidoscopeVisualizer
        from visualizers.starfield import StarfieldVisualizer
        from visualizers.cube_field import CubeFieldVisualizer
        from visualizers.tunnel import TunnelVisualizer
        from visualizers.matrix import MatrixVisualizer
        
        self.visualizers.append(SpectrumVisualizer(screen))
        self.visualizers.append(CircularVisualizer(screen))
        self.visualizers.append(WaveformVisualizer(screen))
        self.visualizers.append(ParticlesVisualizer(screen))
        self.visualizers.append(GridVisualizer(screen))
        self.visualizers.append(KaleidoscopeVisualizer(screen))
        self.visualizers.append(StarfieldVisualizer(screen))
        self.visualizers.append(CubeFieldVisualizer(screen))
        self.visualizers.append(TunnelVisualizer(screen))
        self.visualizers.append(MatrixVisualizer(screen))
        
        self.background_mode = 0 # 0: Black, 1: Image (Placeholder)
        self.bg_image = None

    def set_visualizer(self, index):
        if 0 <= index < len(self.visualizers):
            self.current_index = index

    def toggle_background(self):
        self.background_mode = (self.background_mode + 1) % 2
        # TODO: Load actual image
        
    def next_visualizer(self):
        if not self.visualizers: return
        self.current_index = (self.current_index + 1) % len(self.visualizers)

    def prev_visualizer(self):
        if not self.visualizers: return
        self.current_index = (self.current_index - 1) % len(self.visualizers)

    @property
    def current_visualizer_name(self):
        if not self.visualizers: return "No Visualizer"
        return self.visualizers[self.current_index].name

    def load_background(self, filepath):
        try:
            img = pygame.image.load(filepath)
            # Scale to screen size
            self.bg_image = pygame.transform.scale(img, (self.screen.get_width(), self.screen.get_height()))
            self.background_mode = 1
        except Exception as e:
            print(f"Error loading background: {e}")

    def draw(self, audio_data):
        if self.background_mode == 1 and self.bg_image:
             self.screen.blit(self.bg_image, (0, 0))
        elif self.background_mode == 1:
             # Fallback if image failed or not set
             self.screen.fill((10, 10, 30))
        
        if not self.visualizers: return
        self.visualizers[self.current_index].draw(audio_data)
