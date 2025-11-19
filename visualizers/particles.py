import pygame
import random
import math
from .base import BaseVisualizer

class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(2, 10)
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        self.life = 255

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 5
        return self.life > 0

    def draw(self, screen):
        if self.life > 0:
            # Fade out
            color_with_alpha = list(self.color)
            # Pygame drawing doesn't support alpha directly on primitives easily without a surface,
            # but we can simulate by just drawing smaller or darker.
            # Let's just draw a circle.
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), 3)

class ParticlesVisualizer(BaseVisualizer):
    def __init__(self, screen):
        super().__init__(screen)
        self.name = "Particles"
        self.particles = []
        self.bass_threshold = 50 # Adjust based on audio data scale

    def draw(self, audio_data):
        bass = audio_data.get("bass", 0)
        
        # Spawn particles on bass hit
        # The bass value from AudioEngine is normalized roughly around 0-100+ depending on volume
        # Let's assume if bass > threshold, we spawn.
        # Since our AudioEngine normalization was a bit arbitrary (div by 100000), 
        # let's check the values. If bass is high, spawn.
        
        # Dynamic thresholding or just simple scaling
        if bass > 0.5: # Arbitrary threshold
            center_x, center_y = self.width // 2, self.height // 2
            for _ in range(int(bass * 10)): # More bass = more particles
                color = (
                    random.randint(200, 255),
                    random.randint(50, 150),
                    random.randint(50, 150)
                )
                self.particles.append(Particle(center_x, center_y, color))

        # Update and draw particles
        for p in self.particles[:]:
            if not p.update():
                self.particles.remove(p)
            else:
                p.draw(self.screen)
                
        # Also draw a center circle pulsing with bass
        radius = int(bass * 50)
        pygame.draw.circle(self.screen, (255, 255, 255), (self.width // 2, self.height // 2), radius, 2)
