
# AuditionLab V0.1
# Module 01: Audio Waveform Analysis

from pathlib import Path
import librosa
import librosa.display
import matplotlib.pyplot as plt

# Project paths
root = Path(__file__).resolve().parents[1]
audio_path = root / "02_Audio" / "viola_audition_001.wav"
output_path = root / "05_Results"
output_path.mkdir(exist_ok=True)

# Load audio
y, sr = librosa.load(audio_path, sr=None)

# Calculate duration
duration = len(y) / sr

print("AuditionLab V0.1")
print("Sample rate:", sr, "Hz")
print("Duration:", round(duration, 2), "seconds")

# Plot waveform
plt.figure(figsize=(14, 4))
librosa.display.waveshow(y, sr=sr)

plt.title("AuditionLab - Viola Performance Waveform")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.tight_layout()

# Save research figure
plt.savefig(output_path / "waveform_001.png", dpi=300)
plt.show()
