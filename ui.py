import pygame

class UI:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)

    def draw(self, fps, mode_name):
        fps_text = self.font.render(f"FPS: {int(fps)}", True, (255, 255, 255))
        mode_text = self.font.render(f"Mode: {mode_name}", True, (255, 255, 255))
        
        self.screen.blit(fps_text, (10, 10))
        self.screen.blit(mode_text, (10, 40))
