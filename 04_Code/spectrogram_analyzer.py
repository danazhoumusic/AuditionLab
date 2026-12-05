
# AuditionLab V0.1
# Module 03: Spectrogram Analysis

from pathlib import Path
import librosa
import librosa.display
import numpy as np
import matplotlib.pyplot as plt

# Project paths
root = Path(__file__).resolve().parents[1]
audio_path = root / "02_Audio" / "viola_audition_001.wav"
output_path = root / "05_Results"

# Load first 15 seconds
y, sr = librosa.load(
    audio_path,
    sr=None,
    duration=15
)

# Analysis settings
n_fft = 4096
hop_length = 256

# Short-Time Fourier Transform
D = librosa.stft(
    y,
    n_fft=n_fft,
    hop_length=hop_length
)

# Convert magnitude to decibels
D_db = librosa.amplitude_to_db(
    np.abs(D),
    ref=np.max
)

# Plot spectrogram
plt.figure(figsize=(14, 6))

librosa.display.specshow(
    D_db,
    sr=sr,
    hop_length=hop_length,
    x_axis="time",
    y_axis="linear",
    cmap="magma"
)

plt.ylim(0, 5000)
plt.colorbar(format="%+2.0f dB")
plt.title("AuditionLab - Viola Spectrogram")
plt.xlabel("Time (seconds)")
plt.ylabel("Frequency (Hz)")
plt.tight_layout()

plt.savefig(
    output_path / "spectrogram_001.png",
    dpi=300
)

plt.show()
