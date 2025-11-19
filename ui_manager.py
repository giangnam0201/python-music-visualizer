import pygame
import tkinter as tk
from tkinter import filedialog

class Button:
    def __init__(self, x, y, w, h, text, callback, color=(50, 50, 50), hover_color=(100, 100, 100)):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.callback = callback
        self.color = color
        self.hover_color = hover_color
        self.font = pygame.font.SysFont("Arial", 14)
        self.is_hovered = False

    def draw(self, screen):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=5)
        pygame.draw.rect(screen, (200, 200, 200), self.rect, 1, border_radius=5) # Border
        
        text_surf = self.font.render(self.text, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.is_hovered and event.button == 1:
                self.callback()

class UIManager:
    def __init__(self, screen, visualizer_manager, open_file_callback):
        self.screen = screen
        self.vm = visualizer_manager
        self.open_file_callback = open_file_callback
        self.buttons = []
        self.visible = True # Auto-open
        self.width = 250
        self.height = screen.get_height()
        
        self.font_title = pygame.font.SysFont("Arial", 20, bold=True)
        self.font_header = pygame.font.SysFont("Arial", 16, bold=True)
        
        self.setup_ui()

    def setup_ui(self):
        self.buttons = []
        x = 20
        y = 60
        
        # Controls Section
        self.buttons.append(Button(x, y, 210, 35, "Change Music", self.open_file_callback, color=(0, 100, 0), hover_color=(0, 150, 0)))
        y += 45
        
        # Background Section
        self.buttons.append(Button(x, y, 210, 35, "Set Background Image", self.select_background, color=(0, 0, 100), hover_color=(0, 0, 150)))
        y += 40
        self.buttons.append(Button(x, y, 210, 35, "Clear Background", self.clear_background, color=(50, 50, 50)))
        y += 50
        
        # Visualizers Section
        # Scrollable list if too many? For now just list them.
        for i, viz in enumerate(self.vm.visualizers):
            btn = Button(x, y, 210, 30, viz.name, lambda idx=i: self.vm.set_visualizer(idx))
            self.buttons.append(btn)
            y += 35

    def select_background(self):
        root = tk.Tk()
        root.withdraw()
        file_path = filedialog.askopenfilename(
            title="Select Background Image",
            filetypes=[("Images", "*.jpg *.jpeg *.png *.bmp")]
        )
        if file_path:
            self.vm.load_background(file_path)
        root.destroy()

    def clear_background(self):
        self.vm.background_mode = 0
        self.vm.bg_image = None

    def toggle_visibility(self):
        self.visible = not self.visible

    def draw(self):
        if not self.visible: return
        
        # Draw sidebar background
        s = pygame.Surface((self.width, self.height))
        s.set_alpha(230)
        s.fill((20, 20, 20))
        self.screen.blit(s, (0, 0))
        
        # Draw Titles
        title = self.font_title.render("Visualizer Menu", True, (255, 255, 255))
        self.screen.blit(title, (20, 20))
        
        # Draw Buttons
        for btn in self.buttons:
            btn.draw(self.screen)

    def handle_event(self, event):
        if not self.visible: return
        
        # Consume clicks on sidebar
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.pos[0] < self.width:
                # Handle button clicks
                for btn in self.buttons:
                    btn.handle_event(event)
                return True # Consumed
        
        # Handle hover
        for btn in self.buttons:
            btn.handle_event(event)
        return False
