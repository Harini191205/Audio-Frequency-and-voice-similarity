from audio_record import record_audio
from frequency_analysis import analyze_frequency
from voice_similarity import calculate_similarity

THRESHOLD = 75

print("\n🔹 AUDIO FREQUENCY & VOICE SIMILARITY SYSTEM 🔹\n")

# Record audios
print("1️⃣ Record reference audio")
record_audio("reference_audio.wav")

print("\n2️⃣ Record test audio")
record_audio("test_audio.wav")

# Frequency Analysis
print("\n📊 Frequency Analysis")
freq1 = analyze_frequency("reference_audio.wav")
freq2 = analyze_frequency("test_audio.wav")

print(f"Reference Dominant Frequency: {freq1:.2f} Hz")
print(f"Test Dominant Frequency: {freq2:.2f} Hz")

# Frequency comparison
freq_diff = abs(freq1 - freq2)
print(f"Frequency Difference: {freq_diff:.2f} Hz")

# Voice similarity
print("\n🧠 Voice Similarity Evaluation")
similarity = calculate_similarity("reference_audio.wav", "test_audio.wav")
print(f"Voice Similarity: {similarity:.2f}%")

if similarity >= THRESHOLD:
    print("✅ Voice MATCHED")
else:
    print("❌ Voice NOT MATCHED")
