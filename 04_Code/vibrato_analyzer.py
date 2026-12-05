
# AuditionLab V0.1
# Module 05: Vibrato Analysis - Stage 1

from pathlib import Path
import librosa
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
audio_path = root / "02_Audio" / "viola_audition_001.wav"
output_path = root / "05_Results"

# Select lyrical excerpt
start_time = 65
duration = 32

y, sr = librosa.load(
    audio_path,
    sr=22050,
    offset=start_time,
    duration=duration
)

hop_length = 128

print("Analyzing lyrical viola excerpt...")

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
) + start_time

midi_pitch = librosa.hz_to_midi(f0)

data = pd.DataFrame({
    "time_seconds": times,
    "frequency_hz": f0,
    "midi_pitch": midi_pitch,
    "voiced_probability": voiced_prob
})

data.to_csv(
    output_path / "vibrato_001.csv",
    index=False
)

plt.figure(figsize=(14, 5))

plt.scatter(
    times,
    midi_pitch,
    c=voiced_prob,
    s=4,
    cmap="viridis",
    vmin=0,
    vmax=1
)

plt.colorbar(label="Voiced Probability")
plt.title("AuditionLab - Lyrical Viola Pitch Analysis")
plt.xlabel("Recording Time (seconds)")
plt.ylabel("MIDI Pitch")
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    output_path / "vibrato_001.png",
    dpi=300
)

print("Analysis completed!")

plt.show()
