import numpy as np
import matplotlib.pyplot as plt
import scipy.io.wavfile as wav

def analyze_frequency(filename):
    sr, audio = wav.read(filename)
    audio = audio.flatten()

    # Waveform
    plt.figure(figsize=(10,4))
    plt.plot(audio)
    plt.title("Audio Waveform")
    plt.xlabel("Samples")
    plt.ylabel("Amplitude")
    plt.show()

    # FFT
    fft_vals = np.abs(np.fft.rfft(audio))
    freqs = np.fft.rfftfreq(len(audio), 1/sr)

    plt.figure(figsize=(10,4))
    plt.plot(freqs, fft_vals)
    plt.title("Frequency Spectrum")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Amplitude")
    plt.xlim(0, 5000)
    plt.show()

    dominant_freq = freqs[np.argmax(fft_vals)]
    return dominant_freq
