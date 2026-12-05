
# AuditionLab V0.1
# Module 06: Quantitative Vibrato Analysis

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import detrend

root = Path(__file__).resolve().parents[1]
output_path = root / "05_Results"

data = pd.read_csv(output_path / "vibrato_001.csv")

# Manually selected sustained note
start = 67.5
end = 70.5

note = data[
    data["time_seconds"].between(start, end)
].copy()

times = note["time_seconds"].to_numpy()
pitch = note["midi_pitch"].to_numpy()

if not np.isfinite(pitch).all():
    raise ValueError("Missing pitch estimates.")

# Convert pitch to cents
center = np.median(pitch)
cents = (pitch - center) * 100

# Remove linear pitch drift
signal = detrend(cents)

dt = np.median(np.diff(times))
n_fft = len(signal) * 8

# Frequency analysis
frequencies = np.fft.rfftfreq(n_fft, dt)
spectrum = np.abs(
    np.fft.rfft(
        signal * np.hanning(len(signal)),
        n=n_fft
    )
)

# Search for vibrato between 3 and 9 Hz
mask = (frequencies >= 3) & (frequencies <= 9)

rate = frequencies[mask][np.argmax(spectrum[mask])]

extent = (
    np.percentile(cents, 95)
    - np.percentile(cents, 5)
)

print("AuditionLab - Vibrato Metrics")
print(f"Center MIDI pitch: {center:.2f}")
print(f"Candidate vibrato rate: {rate:.2f} Hz")
print(f"Robust pitch extent: {extent:.2f} cents")

# Plot actual pitch trajectory
plt.figure(figsize=(12, 4))
plt.plot(times, cents, color="steelblue")
plt.axhline(0, linestyle="--", color="gray")

plt.title("AuditionLab - Sustained Note Vibrato")
plt.xlabel("Recording Time (seconds)")
plt.ylabel("Pitch Deviation (cents)")
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    output_path / "vibrato_metrics_001.png",
    dpi=300
)

plt.show()
