
# AuditionLab V0.1
# Lesson 11: Harmonic and Noise Robustness
# Controlled Synthetic Acoustic Evaluation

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

true_rate = 6.0
amplitude = 30.0

# Reproducible random noise
rng = np.random.default_rng(2026)

# Experimental conditions
center_frequencies = [220, 442, 660]
harmonic_counts = [1, 4, 8]
snr_levels = ["Clean", "40 dB", "20 dB", "10 dB"]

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

conditions = list(product(
    center_frequencies,
    harmonic_counts,
    snr_levels
))

results = []
counter = 0
total = len(conditions) * len(configurations)

experiment_start = time.perf_counter()

# Time axis
t = np.arange(int(sr * duration)) / sr

# Ground-truth pitch modulation
true_cents = amplitude * np.sin(
    2 * np.pi * true_rate * t
)

# Generate test signals
for signal_id, condition in enumerate(
    conditions, start=1
):

    center, harmonics, snr_label = condition

    # Instantaneous fundamental frequency
    frequency = center * (
        2 ** (true_cents / 1200)
    )

    # Integrate frequency into phase
    phase = 2 * np.pi * np.cumsum(
        frequency
    ) / sr

    # Harmonic-rich synthetic signal
    clean_signal = np.zeros_like(t)

    for k in range(1, harmonics + 1):

        harmonic_amplitude = 1.0 / k

        clean_signal += (
            harmonic_amplitude
            * np.sin(k * phase)
        )

    # Normalize signal RMS
    clean_signal = (
        clean_signal
        / np.sqrt(np.mean(clean_signal ** 2))
        * 0.2
    )

    # Add controlled white Gaussian noise
    if snr_label == "Clean":

        y = clean_signal.copy()
        measured_snr = np.inf

    else:

        snr_db = float(
            snr_label.split()[0]
        )

        noise = rng.standard_normal(len(t))

        signal_power = np.mean(
            clean_signal ** 2
        )

        target_noise_power = (
            signal_power
            / (10 ** (snr_db / 10))
        )

        noise = noise * np.sqrt(
            target_noise_power
            / np.mean(noise ** 2)
        )

        y = clean_signal + noise

        measured_snr = 10 * np.log10(
            signal_power
            / np.mean(noise ** 2)
        )

    # All configurations receive identical audio
    for config, frame_length, resolution in configurations:

        counter += 1

        print(
            f"\n[{counter}/{total}] "
            f"Signal {signal_id:02d} | "
            f"{config} | "
            f"{center} Hz | "
            f"Harmonics={harmonics} | "
            f"SNR={snr_label}",
            flush=True
        )

        start = time.perf_counter()

        record = {
            "signal_id": signal_id,
            "configuration": config,
            "center_frequency_hz": center,
            "harmonic_count": harmonics,
            "snr_condition": snr_label,
            "measured_snr_db": measured_snr,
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

            estimated = 1200 * np.log2(
                f0 / center
            )

            reference = amplitude * np.sin(
                2 * np.pi * true_rate * times
            )

            # Exclude boundary regions
            mask = (
                (times >= 0.25)
                & (times <= 4.75)
            )

            est = estimated[mask]
            ref = reference[mask]
            frame_times = times[mask]

            valid = np.isfinite(est)

            coverage = np.mean(valid) * 100

            record["coverage_percent"] = coverage

            # Pitch errors on valid frames
            if valid.any():

                record["valid_frame_rmse_cents"] = (
                    np.sqrt(
                        np.mean(
                            (est[valid] - ref[valid]) ** 2
                        )
                    )
                )

            # Full comparison requires continuous tracking
            if not valid.all():

                raise ValueError(
                    f"Incomplete pitch tracking: "
                    f"{coverage:.2f}%"
                )

            rmse = np.sqrt(
                np.mean((est - ref) ** 2)
            )

            bias = np.mean(est - ref)

            # Robust pitch extent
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

            if np.max(spectrum[band]) <= 1e-10:

                raise ValueError(
                    "No detectable modulation peak."
                )

            rate = frequencies[band][
                np.argmax(spectrum[band])
            ]

            record.update({
                "pitch_rmse_cents": rmse,
                "pitch_bias_cents": bias,
                "reference_extent_cents": reference_extent,
                "estimated_extent_cents": estimated_extent,
                "extent_error_cents": extent_error,
                "estimated_rate_hz": rate,
                "rate_error_hz": abs(rate - true_rate),
                "status": "success"
            })

            print(
                f"RMSE: {rmse:.3f} cents | "
                f"Extent error: {extent_error:.3f} cents | "
                f"Coverage: {coverage:.2f}%"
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
            output_path / "robustness_validation_001.csv",
            index=False
        )

# Final experimental data
df = pd.DataFrame(results)

df["successful"] = (
    df["status"] == "success"
)

valid = df[df["successful"]].copy()

# Retain matched conditions
complete_counts = valid.groupby(
    "signal_id"
)["configuration"].nunique()

complete_ids = complete_counts[
    complete_counts == len(configurations)
].index

matched = valid[
    valid["signal_id"].isin(complete_ids)
].copy()

# Report tracking performance across all trials
summary = df.groupby(
    "configuration"
).agg(
    attempted_trials=("signal_id", "count"),
    successful_trials=("successful", "sum"),
    mean_coverage_percent=("coverage_percent", "mean"),
    mean_runtime_seconds=("runtime_seconds", "mean")
)

summary["success_percent"] = (
    summary["successful_trials"]
    / summary["attempted_trials"] * 100
)

# Matched-condition error comparison
if not matched.empty:

    error_summary = matched.groupby(
        "configuration"
    ).agg(
        matched_trials=("signal_id", "count"),
        mean_rmse_cents=("pitch_rmse_cents", "mean"),
        mean_extent_error_cents=("extent_error_cents", "mean"),
        mean_rate_error_hz=("rate_error_hz", "mean"),
        mean_bias_cents=("pitch_bias_cents", "mean")
    )

    summary = summary.join(error_summary)

summary = summary.reset_index()

summary.to_csv(
    output_path / "robustness_summary_001.csv",
    index=False
)

print("\n" + "=" * 60)
print("AuditionLab - Robustness Validation")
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

if not matched.empty:

    axes[0].bar(
        summary["configuration"],
        summary["mean_rmse_cents"],
        color="steelblue"
    )

    axes[1].bar(
        summary["configuration"],
        summary["mean_extent_error_cents"],
        color="darkorange"
    )

axes[0].set_title("Mean Pitch RMSE")
axes[0].set_ylabel("Error (cents)")

axes[1].set_title("Mean Pitch Extent Error")
axes[1].set_ylabel("Error (cents)")

axes[2].bar(
    summary["configuration"],
    summary["success_percent"],
    color="seagreen"
)

axes[2].set_title("Complete Tracking Success")
axes[2].set_ylabel("Success (%)")
axes[2].set_ylim(0, 105)

for ax in axes:
    ax.grid(axis="y", alpha=0.2)

fig.suptitle(
    "AuditionLab - Acoustic Robustness Validation"
)

plt.tight_layout()

plt.savefig(
    output_path / "robustness_validation_001.png",
    dpi=300
)

# Figure 2: Harmonic and noise sensitivity
fig2, axes2 = plt.subplots(
    1, 3, figsize=(17, 5)
)

for config, _, _ in configurations:

    subset = matched[
        matched["configuration"] == config
    ]

    if not subset.empty:

        harmonic_group = subset.groupby(
            "harmonic_count"
        )["pitch_rmse_cents"].mean()

        axes2[0].plot(
            harmonic_group.index,
            harmonic_group.values,
            marker="o",
            color=colors[config],
            label=config
        )

        noise_group = subset.groupby(
            "snr_condition"
        )["pitch_rmse_cents"].mean()

        noise_group = noise_group.reindex(
            snr_levels
        )

        axes2[1].plot(
            snr_levels,
            noise_group.values,
            marker="o",
            color=colors[config],
            label=config
        )

    # Coverage includes incomplete trials
    all_subset = df[
        df["configuration"] == config
    ]

    coverage_group = all_subset.groupby(
        "snr_condition"
    )["coverage_percent"].mean()

    coverage_group = coverage_group.reindex(
        snr_levels
    )

    axes2[2].plot(
        snr_levels,
        coverage_group.values,
        marker="o",
        color=colors[config],
        label=config
    )

axes2[0].set_title("Harmonic Sensitivity")
axes2[0].set_xlabel("Number of Harmonics")
axes2[0].set_ylabel("Mean Pitch RMSE (cents)")
axes2[0].set_xticks(harmonic_counts)

axes2[1].set_title("Noise Sensitivity")
axes2[1].set_xlabel("Signal-to-Noise Ratio")
axes2[1].set_ylabel("Mean Pitch RMSE (cents)")

axes2[2].set_title("Tracking Coverage Under Noise")
axes2[2].set_xlabel("Signal-to-Noise Ratio")
axes2[2].set_ylabel("Mean Coverage (%)")

for ax in axes2:

    ax.grid(alpha=0.2)

    handles, labels = ax.get_legend_handles_labels()

    if handles:
        ax.legend()

fig2.suptitle(
    "AuditionLab - Harmonic and Noise Sensitivity"
)

plt.tight_layout()

plt.savefig(
    output_path / "robustness_sensitivity_001.png",
    dpi=300
)

plt.show()
