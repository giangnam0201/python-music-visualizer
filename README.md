# Python Music Visualizer 🎵

A feature-rich, modular music visualizer built with Python and Pygame.

![Visualizer Screenshot](app.png)

## Features 🚀

- **Modular Architecture**: Easily extensible design.
- **Audio Engine**: Real-time FFT analysis using `numpy`, `pyaudio`, and `soundfile`.
- **File Support**: Plays MP3, WAV, FLAC, OGG, and more.
- **Pro UI System**: Auto-opening sidebar menu for easy control.
- **Background Support**: Load any image (JPG/PNG) as a background.

### 10 Visual Modes 🎨
1. **Spectrum Bars**: Classic frequency analyzer.
2. **Circular Wave**: Radial frequency bars.
3. **Waveform**: Raw audio oscilloscope.
4. **Particles**: Bass-reactive particle explosions.
5. **Retro Grid**: Synthwave-style moving grid with sun and glow.
6. **Kaleidoscope**: Mirrored geometric patterns.
7. **Warp Speed**: Starfield reacting to bass.
8. **Cube Field**: 3D rotating cubes pulsing to the beat.
9. **Tunnel**: Hypnotic concentric circles.
10. **Matrix Rain**: Falling digital characters.

## Installation 🛠️

1. **Clone the repository**:
   ```bash
   git clone https://github.com/giangnam0201/python-music-visualizer.git
   cd python-music-visualizer
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage 🎮

Run the application:
```bash
python main.py
```

### Controls
- **Menu**: Use the sidebar to change music, background, or visualizer.
- **`M`**: Toggle Menu Visibility.
- **`O`**: Open File Browser.
- **`Right Arrow`**: Next Visualizer.
- **`Left Arrow`**: Previous Visualizer.
- **`Space`**: Pause/Play.
- **`ESC`**: Quit.

## Requirements 📦
- Python 3.x
- `pygame`
- `numpy`
- `scipy`
- `pyaudio`
- `soundfile`

## License 📄
MIT License. Feel free to use and modify!
