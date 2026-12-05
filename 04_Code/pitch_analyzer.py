
# AuditionLab V0.1
# Module 04: Pitch Tracking

from pathlib import Path
import librosa
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Project paths
root = Path(__file__).resolve().parents[1]
audio_path = root / "02_Audio" / "viola_audition_001.wav"
output_path = root / "05_Results"

# Load first 15 seconds
y, sr = librosa.load(
    audio_path,
    sr=22050,
    duration=15
)

# Analysis settings
frame_length = 2048
hop_length = 128

print("Analyzing viola pitch...")

# Fundamental frequency estimation
f0, voiced_flag, voiced_prob = librosa.pyin(
    y,
    fmin=librosa.note_to_hz("C3"),
    fmax=librosa.note_to_hz("E7"),
    sr=sr,
    frame_length=frame_length,
    hop_length=hop_length
)

# Convert frames to time
times = librosa.frames_to_time(
    np.arange(len(f0)),
    sr=sr,
    hop_length=hop_length
)

# Convert frequency to MIDI pitch
midi_pitch = librosa.hz_to_midi(f0)

# Save numerical research data
data = pd.DataFrame({
    "time_seconds": times,
    "frequency_hz": f0,
    "midi_pitch": midi_pitch,
    "voiced_probability": voiced_prob
})

data.to_csv(
    output_path / "pitch_001.csv",
    index=False
)

# Plot estimated pitch
plt.figure(figsize=(14, 5))
plt.plot(times, f0, linewidth=1)

plt.title("AuditionLab - Viola Pitch Tracking")
plt.xlabel("Time (seconds)")
plt.ylabel("Fundamental Frequency (Hz)")
plt.grid(alpha=0.25)
plt.tight_layout()

plt.savefig(
    output_path / "pitch_001.png",
    dpi=300
)

print("Pitch analysis completed!")

plt.show()
