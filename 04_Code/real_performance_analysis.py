
# AuditionLab V0.1
# Lesson 10: Real-World Performance Analysis
# Comparative Analysis of Expressive Viola Performance

from pathlib import Path
import time

import librosa
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import detrend

# Project directories
root = Path(__file__).resolve().parents[1]
audio_path = root / "02_Audio"
output_path = root / "05_Results"

# Audio settings
sr = 22050
hop_length = 128
tuning_reference = 442.0

# Performance excerpt
excerpt_start = 65.0
excerpt_end = 97.0

# Selected local analysis region
segment_start = 67.5
segment_end = 70.5

# Load real viola recording
y, sr = librosa.load(
    audio_path / "viola_audition_001.wav",
    sr=sr,
    offset=excerpt_start,
    duration=excerpt_end - excerpt_start
)

# Experimental configurations
configurations = [
    ("T01", 2048, 0.05),
    ("T02", 1024, 0.05),
    ("T05", 1024, 0.02)
]

colors = {
    "T01": "steelblue",
    "T02": "darkorange",
    "T05": "seagreen"
}

results = []
curves = []

# Analyze each configuration
for config, frame_length, resolution in configurations:

    print(
        f"\nAnalyzing {config} | "
        f"Frame={frame_length} | "
        f"Resolution={resolution * 100:.0f} cents",
        flush=True
    )

    start = time.perf_counter()

    # Pitch tracking
    f0, voiced_flag, voiced_prob = librosa.pyin(
        y,
        fmin=librosa.note_to_hz("C3"),
        fmax=librosa.note_to_hz("E7"),
        sr=sr,
        frame_length=frame_length,
        hop_length=hop_length,
        resolution=resolution
    )

    times = librosa.frames_to_time(
        np.arange(len(f0)),
        sr=sr,
        hop_length=hop_length
    ) + excerpt_start

    # MIDI pitch referenced to A4 = 442 Hz
    midi_pitch = 69 + 12 * np.log2(
        f0 / tuning_reference
    )

    coverage = np.mean(
        np.isfinite(f0)
    ) * 100

    # Selected analysis region
    mask = (
        (times >= segment_start)
        & (times <= segment_end)
    )

    local_times = times[mask]
    local_f0 = f0[mask]
    local_midi = midi_pitch[mask]

    valid = np.isfinite(local_f0)

    local_coverage = np.mean(valid) * 100

    relative_cents = np.full(
        len(local_f0), np.nan
    )

    center_hz = np.nan
    center_midi = np.nan
    extent = np.nan
    rate = np.nan

    if valid.any():

        # Median pitch center
        center_hz = np.median(local_f0[valid])

        center_midi = 69 + 12 * np.log2(
            center_hz / tuning_reference
        )

        # Relative pitch deviations
        relative_cents[valid] = 1200 * np.log2(
            local_f0[valid] / center_hz
        )

        # Robust pitch extent
        extent = (
            np.nanpercentile(relative_cents, 95)
            - np.nanpercentile(relative_cents, 5)
        )

    # FFT requires a continuous valid segment
    if valid.all() and len(local_times) > 10:

        signal = detrend(relative_cents)

        dt = np.median(
            np.diff(local_times)
        )

        n_fft = len(signal) * 8

        frequencies = np.fft.rfftfreq(
            n_fft, dt
        )

        spectrum = np.abs(
            np.fft.rfft(
                signal * np.hanning(len(signal)),
                n=n_fft
            )
        )

        band = (
            (frequencies >= 3)
            & (frequencies <= 9)
        )

        if band.any() and np.max(spectrum[band]) > 0:

            rate = frequencies[band][
                np.argmax(spectrum[band])
            ]

    elapsed = time.perf_counter() - start

    results.append({
        "configuration": config,
        "frame_length": frame_length,
        "resolution_cents": resolution * 100,
        "excerpt_coverage_percent": coverage,
        "segment_coverage_percent": local_coverage,
        "segment_start_seconds": segment_start,
        "segment_end_seconds": segment_end,
        "center_frequency_hz": center_hz,
        "center_midi_A442": center_midi,
        "candidate_vibrato_rate_hz": rate,
        "robust_pitch_extent_cents": extent,
        "runtime_seconds": elapsed
    })

    curves.append(pd.DataFrame({
        "configuration": config,
        "time_seconds": times,
        "frequency_hz": f0,
        "midi_pitch_A442": midi_pitch,
        "voiced_probability": voiced_prob
    }))

    print(f"Excerpt coverage: {coverage:.2f}%")
    print(f"Segment coverage: {local_coverage:.2f}%")
    print(f"Pitch center: {center_hz:.3f} Hz")
    print(f"Candidate vibrato rate: {rate:.3f} Hz")
    print(f"Robust pitch extent: {extent:.3f} cents")
    print(f"Runtime: {elapsed:.3f} seconds")

# Save results
summary = pd.DataFrame(results)
pitch_data = pd.concat(curves, ignore_index=True)

summary.to_csv(
    output_path / "real_performance_summary_001.csv",
    index=False
)

pitch_data.to_csv(
    output_path / "real_performance_pitch_001.csv",
    index=False
)

print("\n" + "=" * 60)
print("AuditionLab - Real Performance Analysis")
print("=" * 60)
print(summary.to_string(index=False))

# Figure 1: Full excerpt pitch trajectories
fig, axes = plt.subplots(
    3, 1,
    figsize=(16, 9),
    sharex=True,
    sharey=True
)

for ax, (config, _, _) in zip(
    axes, configurations
):

    subset = pitch_data[
        pitch_data["configuration"] == config
    ]

    ax.plot(
        subset["time_seconds"],
        subset["midi_pitch_A442"],
        color=colors[config],
        linewidth=0.9
    )

    ax.axvspan(
        segment_start,
        segment_end,
        color="gray",
        alpha=0.15
    )

    ax.set_title(config)
    ax.set_ylabel("MIDI Pitch (A442)")
    ax.grid(alpha=0.2)

axes[-1].set_xlabel("Time (seconds)")

fig.suptitle(
    "AuditionLab - Real Viola Pitch Trajectories"
)

plt.tight_layout()

plt.savefig(
    output_path / "real_performance_001.png",
    dpi=300
)

# Figure 2: Local pitch comparison
fig2, axes2 = plt.subplots(
    2, 1,
    figsize=(14, 8),
    sharex=True
)

for config, _, _ in configurations:

    subset = pitch_data[
        (pitch_data["configuration"] == config)
        & (pitch_data["time_seconds"] >= segment_start)
        & (pitch_data["time_seconds"] <= segment_end)
    ]

    center = summary.loc[
        summary["configuration"] == config,
        "center_frequency_hz"
    ].iloc[0]

    cents = 1200 * np.log2(
        subset["frequency_hz"] / center
    )

    axes2[0].plot(
        subset["time_seconds"],
        subset["frequency_hz"],
        label=config,
        color=colors[config],
        linewidth=1.3
    )

    axes2[1].plot(
        subset["time_seconds"],
        cents,
        label=config,
        color=colors[config],
        linewidth=1.3
    )

axes2[0].set_title("Absolute Pitch Trajectories")
axes2[0].set_ylabel("Frequency (Hz)")

axes2[1].set_title("Median-Centered Pitch Deviations")
axes2[1].set_ylabel("Pitch Deviation (cents)")
axes2[1].set_xlabel("Time (seconds)")
axes2[1].axhline(
    0,
    color="gray",
    linestyle="--",
    alpha=0.5
)

for ax in axes2:
    ax.legend()
    ax.grid(alpha=0.2)

fig2.suptitle(
    "AuditionLab - Local Expressive Pitch Analysis"
)

plt.tight_layout()

plt.savefig(
    output_path / "real_performance_vibrato_001.png",
    dpi=300
)

# Figure 3: Measurement comparison
fig3, axes3 = plt.subplots(
    1, 3, figsize=(15, 5)
)

metrics = [
    (
        "candidate_vibrato_rate_hz",
        "Candidate Vibrato Rate",
        "Rate (Hz)"
    ),
    (
        "robust_pitch_extent_cents",
        "Robust Pitch Extent",
        "Extent (cents)"
    ),
    (
        "excerpt_coverage_percent",
        "Pitch Tracking Coverage",
        "Coverage (%)"
    )
]

for ax, (column, title, ylabel) in zip(
    axes3, metrics
):

    ax.bar(
        summary["configuration"],
        summary[column],
        color=[
            colors[c]
            for c in summary["configuration"]
        ]
    )

    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", alpha=0.2)

fig3.suptitle(
    "AuditionLab - Real Performance Comparison"
)

plt.tight_layout()

plt.savefig(
    output_path / "real_performance_comparison_001.png",
    dpi=300
)

plt.show()
