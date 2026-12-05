
# AuditionLab V0.1
# Lesson 07: Synthetic Vibrato Validation
# Stage 1: Ground Truth Generation

from pathlib import Path
import numpy as np
import pandas as pd
import soundfile as sf
import matplotlib.pyplot as plt

# Project paths
root = Path(__file__).resolve().parents[1]
audio_path = root / "02_Audio"
output_path = root / "05_Results"

# Ground truth parameters
sr = 44100
duration = 5
center_frequency = 442.0
vibrato_rate = 5.0
vibrato_depth = 20.0

# Generate time axis
t = np.arange(int(sr * duration)) / sr

# Generate vibrato in cents
cents = vibrato_depth * np.sin(
    2 * np.pi * vibrato_rate * t
)

# Convert cents to instantaneous frequency
frequency = center_frequency * 2 ** (
    cents / 1200
)

# Generate continuous phase
phase = 2 * np.pi * np.cumsum(frequency) / sr

# Generate synthetic audio signal
y = 0.5 * np.sin(phase)

# Save synthetic audio
sf.write(
    audio_path / "synthetic_vibrato_001.wav",
    y,
    sr,
    subtype="PCM_24"
)

# Save ground truth data
data = pd.DataFrame({
    "time_seconds": t,
    "frequency_hz": frequency,
    "pitch_deviation_cents": cents
})

data.to_csv(
    output_path / "synthetic_ground_truth_001.csv",
    index=False
)

# Visualize ground truth
plt.figure(figsize=(14, 4))
plt.plot(t, cents, color="steelblue")
plt.axhline(0, linestyle="--", color="gray")

plt.title("AuditionLab - Synthetic Vibrato Ground Truth")
plt.xlabel("Time (seconds)")
plt.ylabel("Pitch Deviation (cents)")
plt.ylim(-30, 30)
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    output_path / "synthetic_vibrato_001.png",
    dpi=300
)

# Display experiment parameters
print("AuditionLab - Synthetic Vibrato")
print(f"Center frequency: {center_frequency} Hz")
print(f"Vibrato rate: {vibrato_rate} Hz")
print(f"Vibrato depth: {vibrato_depth} cents")
print(f"Peak-to-peak extent: {2 * vibrato_depth} cents")
print("Synthetic audio generated successfully!")

plt.show()
