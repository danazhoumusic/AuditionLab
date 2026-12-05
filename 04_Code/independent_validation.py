
# AuditionLab V0.1
# Lesson 09: Independent Validation
# Multi-condition Synthetic Vibrato Evaluation

from pathlib import Path
from itertools import product
import time

import librosa
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import detrend

# Project directories
root = Path(__file__).resolve().parents[1]
output_path = root / "05_Results"
output_path.mkdir(exist_ok=True)

# Fixed experimental settings
sr = 22050
duration = 5.0
hop_length = 128

# Independent test conditions
center_frequencies = [220, 442, 660]
vibrato_rates = [4, 6, 8]
vibrato_amplitudes = [10, 30, 50]

# Baseline and candidate configurations
configurations = [
    ("T01", 2048, 0.05),
    ("T02", 1024, 0.05),
    ("T05", 1024, 0.02)
]

conditions = list(product(
    center_frequencies,
    vibrato_rates,
    vibrato_amplitudes
))

results = []
counter = 0
total = len(conditions) * len(configurations)

experiment_start = time.perf_counter()

# Generate independent synthetic signals
for signal_id, condition in enumerate(
    conditions, start=1
):

    center, true_rate, amplitude = condition

    t = np.arange(
        int(sr * duration)
    ) / sr

    # Ground-truth pitch modulation
    true_cents = amplitude * np.sin(
        2 * np.pi * true_rate * t
    )

    # Convert cents to instantaneous frequency
    frequency = center * (
        2 ** (true_cents / 1200)
    )

    # Integrate frequency into phase
    phase = 2 * np.pi * np.cumsum(
        frequency
    ) / sr

    # Generate synthetic audio
    y = 0.5 * np.sin(phase)

    for config, frame_length, resolution in configurations:

        counter += 1

        print(
            f"\n[{counter}/{total}] "
            f"Signal {signal_id:02d} | "
            f"{config} | "
            f"{center} Hz | "
            f"Rate={true_rate} Hz | "
            f"Amplitude=±{amplitude} cents",
            flush=True
        )

        start = time.perf_counter()

        record = {
            "signal_id": signal_id,
            "configuration": config,
            "center_frequency_hz": center,
            "true_rate_hz": true_rate,
            "amplitude_cents": amplitude,
            "frame_length": frame_length,
            "resolution_cents": resolution * 100
        }

        try:

            # Pitch estimation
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
            )

            estimated_cents = 1200 * np.log2(
                f0 / center
            )

            # Analytical ground truth
            reference = amplitude * np.sin(
                2 * np.pi * true_rate * times
            )

            # Exclude boundary regions
            mask = (
                (times >= 0.25)
                & (times <= 4.75)
            )

            est = estimated_cents[mask]
            ref = reference[mask]
            frame_times = times[mask]

            coverage = (
                np.mean(np.isfinite(est)) * 100
            )

            record["coverage_percent"] = coverage

            if not np.isfinite(est).all():
                raise ValueError(
                    f"Incomplete pitch tracking: "
                    f"{coverage:.2f}%"
                )

            # Pitch error metrics
            rmse = np.sqrt(
                np.mean((est - ref) ** 2)
            )

            bias = np.mean(est - ref)

            # Robust vibrato extent
            reference_extent = (
                np.percentile(ref, 95)
                - np.percentile(ref, 5)
            )

            estimated_extent = (
                np.percentile(est, 95)
                - np.percentile(est, 5)
            )

            extent_error = abs(
                estimated_extent - reference_extent
            )

            # Vibrato rate estimation
            signal = detrend(est)

            dt = np.median(
                np.diff(frame_times)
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

            rate = frequencies[band][
                np.argmax(spectrum[band])
            ]

            rate_error = abs(
                rate - true_rate
            )

            record.update({
                "estimated_rate_hz": rate,
                "rate_error_hz": rate_error,
                "reference_extent_cents": reference_extent,
                "estimated_extent_cents": estimated_extent,
                "extent_error_cents": extent_error,
                "pitch_rmse_cents": rmse,
                "pitch_bias_cents": bias,
                "status": "success"
            })

            print(
                f"RMSE: {rmse:.3f} cents | "
                f"Extent error: {extent_error:.3f} cents | "
                f"Rate error: {rate_error:.4f} Hz"
            )

        except Exception as error:

            record["status"] = str(error)

            print(f"Failed: {error}")

        record["runtime_seconds"] = (
            time.perf_counter() - start
        )

        results.append(record)

        # Save progress after every trial
        pd.DataFrame(results).to_csv(
            output_path / "independent_validation_001.csv",
            index=False
        )

# Final results
df = pd.DataFrame(results)

valid = df[
    df["status"] == "success"
].copy()

if valid.empty:
    raise RuntimeError(
        "No successful experiments."
    )

# Successful trials per configuration
counts = valid.groupby(
    "configuration"
).size()

# Matched-condition comparison:
# retain signals successfully evaluated
# by all three configurations
matched_ids = counts.index

complete_ids = valid.groupby(
    "signal_id"
)["configuration"].nunique()

complete_ids = complete_ids[
    complete_ids == len(configurations)
].index

matched = valid[
    valid["signal_id"].isin(complete_ids)
].copy()

if matched.empty:
    raise RuntimeError(
        "No complete matched test conditions."
    )

# Summary statistics
summary = matched.groupby(
    "configuration"
).agg(
    matched_trials=("signal_id", "count"),
    mean_rmse_cents=("pitch_rmse_cents", "mean"),
    std_rmse_cents=("pitch_rmse_cents", "std"),
    mean_extent_error_cents=("extent_error_cents", "mean"),
    mean_rate_error_hz=("rate_error_hz", "mean"),
    mean_bias_cents=("pitch_bias_cents", "mean"),
    mean_runtime_seconds=("runtime_seconds", "mean")
)

summary["successful_trials"] = counts
summary["attempted_trials"] = len(conditions)

summary["success_percent"] = (
    summary["successful_trials"]
    / summary["attempted_trials"] * 100
)

summary = summary.reset_index()

summary.to_csv(
    output_path / "independent_validation_summary_001.csv",
    index=False
)

print("\n" + "=" * 60)
print("AuditionLab - Independent Validation")
print("=" * 60)

print(f"Total trials: {len(df)}")
print(f"Successful trials: {len(valid)}")
print(f"Matched signals: {len(complete_ids)}")

print(summary.to_string(index=False))

print(
    f"\nTotal runtime: "
    f"{time.perf_counter() - experiment_start:.2f} seconds"
)

# Figure 1: Overall comparison
fig, axes = plt.subplots(
    1, 3, figsize=(16, 5)
)

axes[0].bar(
    summary["configuration"],
    summary["mean_rmse_cents"],
    color="steelblue"
)

axes[0].set_title("Mean Pitch RMSE")
axes[0].set_ylabel("Error (cents)")

axes[1].bar(
    summary["configuration"],
    summary["mean_extent_error_cents"],
    color="darkorange"
)

axes[1].set_title("Mean Vibrato Extent Error")
axes[1].set_ylabel("Error (cents)")

axes[2].bar(
    summary["configuration"],
    summary["mean_rate_error_hz"],
    color="seagreen"
)

axes[2].set_title("Mean Vibrato Rate Error")
axes[2].set_ylabel("Error (Hz)")

for ax in axes:
    ax.grid(axis="y", alpha=0.2)

fig.suptitle(
    "AuditionLab - Independent Validation"
)

plt.tight_layout()

plt.savefig(
    output_path / "independent_validation_001.png",
    dpi=300
)

# Figure 2: Parameter sensitivity
fig2, axes2 = plt.subplots(
    1, 3, figsize=(17, 5)
)

variables = [
    ("true_rate_hz", "Vibrato Rate (Hz)"),
    ("amplitude_cents", "Vibrato Amplitude (cents)"),
    ("center_frequency_hz", "Center Frequency (Hz)")
]

for ax, (variable, label) in zip(
    axes2, variables
):

    for config, _, _ in configurations:

        subset = matched[
            matched["configuration"] == config
        ]

        grouped = subset.groupby(
            variable
        )["pitch_rmse_cents"].mean()

        ax.plot(
            grouped.index,
            grouped.values,
            marker="o",
            label=config
        )

    ax.set_xlabel(label)
    ax.set_ylabel("Mean Pitch RMSE (cents)")
    ax.grid(alpha=0.2)
    ax.legend()

fig2.suptitle(
    "AuditionLab - Parameter Sensitivity"
)

plt.tight_layout()

plt.savefig(
    output_path / "independent_sensitivity_001.png",
    dpi=300
)

plt.show()
