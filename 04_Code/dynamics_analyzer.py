
# AuditionLab V0.1
# Module 02: Dynamics Analysis

from pathlib import Path
import librosa
import numpy as np
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
audio_path = root / "02_Audio" / "viola_audition_001.wav"
output_path = root / "05_Results"

# Load audio
y, sr = librosa.load(audio_path, sr=None)

# Analysis settings
frame_length = 2048
hop_length = 512

# Calculate RMS amplitude
rms = librosa.feature.rms(
    y=y,
    frame_length=frame_length,
    hop_length=hop_length
)[0]

# Convert to decibels relative to full scale
rms_db = librosa.amplitude_to_db(
    rms, ref=1.0, top_db=None
)

# Convert frames to time
times = librosa.frames_to_time(
    np.arange(len(rms)),
    sr=sr,
    hop_length=hop_length
)

# Plot dynamics
plt.figure(figsize=(14, 4))
plt.plot(times, rms_db, linewidth=0.8)

plt.title("AuditionLab - RMS Dynamics Analysis")
plt.xlabel("Time (seconds)")
plt.ylabel("RMS Level (dBFS)")
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    output_path / "dynamics_001.png",
    dpi=300
)

plt.show()
