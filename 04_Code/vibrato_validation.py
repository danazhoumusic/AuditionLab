
# AuditionLab V0.1
# Lesson 07 - Stage 2
# Synthetic Vibrato Validation

from pathlib import Path
import librosa
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import detrend

root = Path(__file__).resolve().parents[1]

audio_path = root / "02_Audio"
output_path = root / "05_Results"

# Load synthetic audio
y, sr = librosa.load(
    audio_path / "synthetic_vibrato_001.wav",
    sr=22050
)

hop_length = 128

print("Analyzing synthetic vibrato...")

# Estimate fundamental frequency
f0, voiced_flag, voiced_prob = librosa.pyin(
    y,
    fmin=librosa.note_to_hz("C3"),
    fmax=librosa.note_to_hz("E7"),
    sr=sr,
    frame_length=2048,
    hop_length=hop_length,
    resolution=0.05
)

times = librosa.frames_to_time(
    np.arange(len(f0)),
    sr=sr,
    hop_length=hop_length
)

# Convert estimated frequency to cents
estimated = 1200 * np.log2(f0 / 442.0)

# Load ground truth
truth = pd.read_csv(
    output_path / "synthetic_ground_truth_001.csv"
)

reference = np.interp(
    times,
    truth["time_seconds"],
    truth["pitch_deviation_cents"]
)

# Exclude boundary frames
mask = (times >= 0.25) & (times <= 4.75)

if not np.isfinite(estimated[mask]).all():
    raise ValueError("Missing pitch estimates.")

t = times[mask]
est = estimated[mask]
ref = reference[mask]

# Estimate vibrato rate
signal = detrend(est)
dt = np.median(np.diff(t))
n_fft = len(signal) * 8

frequencies = np.fft.rfftfreq(n_fft, dt)

spectrum = np.abs(
    np.fft.rfft(
        signal * np.hanning(len(signal)),
        n=n_fft
    )
)

band = (frequencies >= 3) & (frequencies <= 9)

rate = frequencies[band][
    np.argmax(spectrum[band])
]

# Compare equivalent extent metrics
estimated_extent = (
    np.percentile(est, 95)
    - np.percentile(est, 5)
)

reference_extent = (
    np.percentile(ref, 95)
    - np.percentile(ref, 5)
)

# Calculate errors
rate_error = abs(rate - 5.0)

extent_error = abs(
    estimated_extent - reference_extent
)

rmse = np.sqrt(np.mean((est - ref) ** 2))

# Display results
print("\nAuditionLab - Validation Results")
print(f"True vibrato rate: 5.00 Hz")
print(f"Estimated vibrato rate: {rate:.2f} Hz")
print(f"Rate error: {rate_error:.2f} Hz")

print(f"Reference robust extent: {reference_extent:.2f} cents")
print(f"Estimated robust extent: {estimated_extent:.2f} cents")
print(f"Extent error: {extent_error:.2f} cents")

print(f"Pitch RMSE: {rmse:.2f} cents")

# Save comparison data
pd.DataFrame({
    "time_seconds": t,
    "ground_truth_cents": ref,
    "estimated_cents": est,
    "error_cents": est - ref
}).to_csv(
    output_path / "validation_001.csv",
    index=False
)

# Plot comparison
plt.figure(figsize=(14, 5))

plt.plot(
    t, ref,
    label="Ground Truth",
    color="steelblue"
)

plt.plot(
    t, est,
    label="pYIN Estimate",
    color="darkorange",
    alpha=0.85
)

plt.title("AuditionLab - Synthetic Vibrato Validation")
plt.xlabel("Time (seconds)")
plt.ylabel("Pitch Deviation (cents)")
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    output_path / "validation_001.png",
    dpi=300
)

plt.show()
