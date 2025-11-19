import numpy as np
import pyaudio
import soundfile as sf

class AudioEngine:
    def __init__(self):
        self.chunk = 1024
        self.paused = False
        self.p = pyaudio.PyAudio()
        self.stream = None
        self.current_data = None
        self.audio_data = None
        self.position = 0

    def load_file(self, filepath):
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        
        # Load audio file using soundfile
        # data is (n_frames, n_channels)
        data, samplerate = sf.read(filepath, dtype='int16')
        self.audio_data = data
        self.samplerate = samplerate
        self.position = 0
        
        # Handle channels
        self.channels = data.shape[1] if len(data.shape) > 1 else 1
        
        self.stream = self.p.open(
            format=pyaudio.paInt16,
            channels=self.channels,
            rate=samplerate,
            output=True,
            stream_callback=self._callback
        )
        self.stream.start_stream()

    def _callback(self, in_data, frame_count, time_info, status):
        if self.paused:
            return (bytes(frame_count * self.channels * 2), pyaudio.paContinue)
            
        end_pos = self.position + frame_count
        if end_pos > len(self.audio_data):
            # Loop or stop? Let's stop for now, or pad with silence
            remaining = len(self.audio_data) - self.position
            data = self.audio_data[self.position:]
            self.position = len(self.audio_data) # End
            
            # Pad with zeros if needed
            if remaining < frame_count:
                padding = np.zeros((frame_count - remaining, self.channels), dtype='int16')
                if self.channels == 1:
                    data = np.concatenate((data, padding))
                else:
                    data = np.vstack((data, padding))
                return (data.tobytes(), pyaudio.paComplete)
        else:
            data = self.audio_data[self.position:end_pos]
            self.position = end_pos
            
        self.current_data = data.tobytes()
        return (data.tobytes(), pyaudio.paContinue)

    def toggle_pause(self):
        self.paused = not self.paused

    def get_audio_data(self):
        if not self.stream or not self.stream.is_active() or self.current_data is None:
            return {
                "bass": 0, "mid": 0, "treble": 0,
                "spectrum": np.zeros(self.chunk // 2)
            }

        try:
            # Convert raw bytes back to numpy for FFT
            # We can use the data we just sent to the stream, but self.current_data is bytes
            data_int = np.frombuffer(self.current_data, dtype=np.int16)
            
            # Handle stereo
            if self.channels == 2:
                data_int = data_int[::2]

            # FFT
            # Pad or truncate to chunk size if necessary for consistent FFT
            if len(data_int) < self.chunk:
                data_int = np.pad(data_int, (0, self.chunk - len(data_int)))
            elif len(data_int) > self.chunk:
                data_int = data_int[:self.chunk]

            fft_data = np.fft.fft(data_int)
            fft_freq = np.abs(fft_data[:len(data_int)//2])
            
            # Remove DC offset and very low frequencies (first few bins are usually garbage/too high)
            fft_freq = fft_freq[4:]
            
            # Normalize
            fft_freq = fft_freq / 1000000 # Adjusted scaling for int16
            
            # Bands
            bass = np.mean(fft_freq[:20])
            mid = np.mean(fft_freq[20:100])
            treble = np.mean(fft_freq[100:])

            return {
                "bass": bass,
                "mid": mid,
                "treble": treble,
                "spectrum": fft_freq
            }
        except Exception as e:
            # print(f"Error in FFT: {e}")
            return {
                "bass": 0, "mid": 0, "treble": 0,
                "spectrum": np.zeros(self.chunk // 2)
            }
