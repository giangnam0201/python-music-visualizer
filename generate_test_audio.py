import wave
import math
import struct

def generate_sine_wave(filename, duration=5, freq=440, rate=44100):
    with wave.open(filename, 'w') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        
        data = []
        for i in range(int(duration * rate)):
            # Modulate frequency to make it interesting
            modulated_freq = freq + 200 * math.sin(i / rate * 2 * math.pi)
            sample = int(32767 * 0.5 * math.sin(i / rate * modulated_freq * 2 * math.pi))
            data.append(struct.pack('<h', sample))
            
        wf.writeframes(b''.join(data))

if __name__ == "__main__":
    generate_sine_wave("test.wav")
    print("Generated test.wav")
