import pygame
import sys
import tkinter as tk
from tkinter import filedialog
from audio_engine import AudioEngine
from visualizer_manager import VisualizerManager
from ui import UI
from ui_manager import UIManager

# Constants
WIDTH, HEIGHT = 1280, 720
FPS = 60

def open_file_dialog(audio_engine):
    root = tk.Tk()
    root.withdraw() # Hide main window
    file_path = filedialog.askopenfilename(
        title="Select Audio File",
        filetypes=[("Audio Files", "*.mp3 *.wav *.flac *.ogg")]
    )
    if file_path:
        try:
            audio_engine.load_file(file_path)
        except Exception as e:
            print(f"Error loading file: {e}")
    root.destroy()

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
    pygame.display.set_caption("Python Music Visualizer")
    clock = pygame.time.Clock()

    # Initialize modules
    audio_engine = AudioEngine()
    visualizer_manager = VisualizerManager(screen)
    ui = UI(screen)
    
    # Wrapper to pass audio_engine
    def open_file_callback():
        open_file_dialog(audio_engine)
        
    ui_manager = UIManager(screen, visualizer_manager, open_file_callback)

    # Try loading test file, if not, open dialog
    try:
        audio_engine.load_file("test.wav")
    except:
        print("test.wav not found, please select a file.")
        pass

    running = True
    while running:
        clock.tick(FPS)
        
        # Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Pass events to UI Manager
            ui_manager.handle_event(event)
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_RIGHT:
                    visualizer_manager.next_visualizer()
                elif event.key == pygame.K_LEFT:
                    visualizer_manager.prev_visualizer()
                elif event.key == pygame.K_SPACE:
                    audio_engine.toggle_pause()
                elif event.key == pygame.K_o:
                    open_file_dialog(audio_engine)
                elif event.key == pygame.K_m:
                    ui_manager.toggle_visibility()

        # Update
        audio_data = audio_engine.get_audio_data()
        
        # Draw
        screen.fill((0, 0, 0))
        visualizer_manager.draw(audio_data)
        ui.draw(clock.get_fps(), visualizer_manager.current_visualizer_name)
        ui_manager.draw()
        
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
