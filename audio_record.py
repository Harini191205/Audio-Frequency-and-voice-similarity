import sounddevice as sd
import scipy.io.wavfile as wav

SAMPLE_RATE = 44100
DURATION = 3

def record_audio(filename):
    print("🎙 Recording... Speak or play sound now")
    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1
    )
    sd.wait()
    wav.write(filename, SAMPLE_RATE, audio)
    print(f"✅ Saved: {filename}")
