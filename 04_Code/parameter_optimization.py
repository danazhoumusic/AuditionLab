
# AuditionLab V0.1
# Lesson 08: Parameter Optimization

from pathlib import Path
import time
import librosa
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import detrend

root = Path(__file__).resolve().parents[1]
audio_path = root / "02_Audio"
output_path = root / "05_Results"

# Load synthetic audio and ground truth
y, sr = librosa.load(
    audio_path / "synthetic_vibrato_001.wav",
    sr=22050
)

truth = pd.read_csv(
    output_path / "synthetic_ground_truth_001.csv"
)

# Fixed parameters
hop_length = 128
center_frequency = 442.0
true_rate = 5.0

# Experimental conditions
experiments = [
    ("T01", 2048, 0.05),
    ("T02", 1024, 0.05),
    ("T03", 512, 0.05),
    ("T04", 2048, 0.02),
    ("T05", 1024, 0.02),
    ("T06", 512, 0.02)
]

results = []
curves = []

for test, frame_length, resolution in experiments:

    print(
        f"\nRunning {test}: "
        f"frame={frame_length}, "
        f"resolution={resolution * 100:.0f} cents",
        flush=True
    )

    start = time.perf_counter()

    try:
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
            f0 / center_frequency
        )

        reference = np.interp(
            times,
            truth["time_seconds"],
            truth["pitch_deviation_cents"]
        )

        # Evaluation interval
        mask = (times >= 0.25) & (times <= 4.75)

        t = times[mask]
        est = estimated[mask]
        ref = reference[mask]

        coverage = np.mean(np.isfinite(est)) * 100

        if not np.isfinite(est).all():
            raise ValueError(
                f"Incomplete pitch tracking: {coverage:.2f}%"
            )

        # Vibrato rate estimation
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

        # Robust vibrato extent
        reference_extent = (
            np.percentile(ref, 95)
            - np.percentile(ref, 5)
        )

        estimated_extent = (
            np.percentile(est, 95)
            - np.percentile(est, 5)
        )

        # Error metrics
        rate_error = abs(rate - true_rate)

        extent_error = abs(
            estimated_extent - reference_extent
        )

        rmse = np.sqrt(
            np.mean((est - ref) ** 2)
        )

        bias = np.mean(est - ref)

        elapsed = time.perf_counter() - start

        results.append({
            "test": test,
            "frame_length": frame_length,
            "window_ms": frame_length / sr * 1000,
            "resolution_cents": resolution * 100,
            "coverage_percent": coverage,
            "estimated_rate_hz": rate,
            "rate_error_hz": rate_error,
            "reference_extent_cents": reference_extent,
            "estimated_extent_cents": estimated_extent,
            "extent_error_cents": extent_error,
            "pitch_rmse_cents": rmse,
            "pitch_bias_cents": bias,
            "runtime_seconds": elapsed,
            "status": "success"
        })

        curves.append(pd.DataFrame({
            "test": test,
            "time_seconds": t,
            "ground_truth_cents": ref,
            "estimated_cents": est,
            "error_cents": est - ref
        }))

        print(f"Rate: {rate:.4f} Hz")
        print(f"Extent: {estimated_extent:.2f} cents")
        print(f"RMSE: {rmse:.2f} cents")
        print(f"Runtime: {elapsed:.2f} seconds")

    except Exception as error:

        results.append({
            "test": test,
            "frame_length": frame_length,
            "resolution_cents": resolution * 100,
            "status": str(error)
        })

        print(f"{test} failed: {error}")

    # Save progress after each experiment
    pd.DataFrame(results).to_csv(
        output_path / "optimization_001.csv",
        index=False
    )

# Final results
df = pd.DataFrame(results)

print("\nAuditionLab - Optimization Results")
print(df.to_string(index=False))

valid = df[df["status"] == "success"].copy()

if valid.empty:
    raise RuntimeError("No successful experiments.")

pd.concat(curves, ignore_index=True).to_csv(
    output_path / "optimization_curves_001.csv",
    index=False
)

# Rank by pitch RMSE
ranked = valid.sort_values("pitch_rmse_cents")
best = ranked.iloc[0]

print("\nLowest RMSE configuration:")
print(best.to_string())

# Visualization
fig, axes = plt.subplots(1, 3, figsize=(16, 5))

axes[0].bar(
    valid["test"],
    valid["pitch_rmse_cents"],
    color="steelblue"
)
axes[0].set_title("Pitch RMSE")
axes[0].set_ylabel("Error (cents)")

axes[1].bar(
    valid["test"],
    valid["extent_error_cents"],
    color="darkorange"
)
axes[1].set_title("Vibrato Extent Error")
axes[1].set_ylabel("Error (cents)")

axes[2].bar(
    valid["test"],
    valid["rate_error_hz"],
    color="seagreen"
)
axes[2].set_title("Vibrato Rate Error")
axes[2].set_ylabel("Error (Hz)")

for ax in axes:
    ax.grid(axis="y", alpha=0.2)

fig.suptitle(
    "AuditionLab - Parameter Optimization"
)

plt.tight_layout()

plt.savefig(
    output_path / "optimization_001.png",
    dpi=300
)

plt.show()
