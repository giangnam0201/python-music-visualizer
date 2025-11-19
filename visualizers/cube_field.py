import pygame
import math
import random
from .base import BaseVisualizer

class Cube:
    def __init__(self, x, y, z, size, color):
        self.x = x
        self.y = y
        self.z = z
        self.size = size
        self.color = color
        self.base_z = z

    def project(self, w, h, fov=300):
        factor = fov / (fov + self.z)
        x = self.x * factor + w / 2
        y = self.y * factor + h / 2
        size = self.size * factor
        return x, y, size

class CubeFieldVisualizer(BaseVisualizer):
    def __init__(self, screen):
        super().__init__(screen)
        self.name = "Cube Field"
        self.cubes = []
        for i in range(50):
            x = random.randint(-400, 400)
            y = random.randint(-300, 300)
            z = random.randint(0, 500)
            color = (random.randint(50, 255), random.randint(50, 255), 255)
            self.cubes.append(Cube(x, y, z, 20, color))
        self.angle = 0

    def draw(self, audio_data):
        bass = audio_data.get("bass", 0)
        self.angle += 0.02 + bass * 0.05
        
        # Sort cubes by Z for depth
        self.cubes.sort(key=lambda c: -c.z)
        
        for cube in self.cubes:
            # Rotate
            rx = cube.x * math.cos(self.angle) - cube.z * math.sin(self.angle)
            rz = cube.x * math.sin(self.angle) + cube.z * math.cos(self.angle)
            
            # Pulse Z
            cube.z = cube.base_z - bass * 100
            if cube.z < -200: cube.z += 500
            
            # Project
            # Simple projection of a square face for now
            factor = 300 / (300 + rz + 400) # Offset Z to be in front
            x = rx * factor + self.width / 2
            y = cube.y * factor + self.height / 2
            size = cube.size * factor * (1 + bass)
            
            if size > 0:
                r = max(0, min(255, int(cube.color[0] * (1 + bass))))
                g = max(0, min(255, int(cube.color[1] * (1 + bass))))
                b = 255
                pygame.draw.rect(self.screen, (r, g, b), (x - size/2, y - size/2, size, size))
