# AuditionLab — Research Log

**Dana Zhou | AuditionLab v0.1 | Consolidated December 4, 2026**

This log preserves the chronological research record. Editorial consolidation and retrospective data checks are documented in the final entry; the original log should be retained separately.

## 2026-11-19 | Day 01

**Objective:** Develop an initial computational audio analysis pipeline for professional viola performance.

**Dataset:** A self-recorded orchestral audition recording, 221.478 seconds in duration.

**Implemented Modules:**

- Waveform visualization
- RMS amplitude analysis
- STFT spectrogram
- Fundamental frequency estimation using pYIN
- Numerical data export

**Preliminary Observations:**

- 2,584 pitch-analysis frames were generated from a 15-second excerpt.
- Fundamental frequency estimates were available for 92.1% of frames.
- Only 27.0% of all frames contained pitch estimates with voiced probability of at least 0.5.

**Research Limitations:**
Pitch estimation accuracy has not yet been validated against reference annotations. Voiced probability should not be interpreted as pitch accuracy.

**Next Step:** Investigate sustained-note pitch trajectories and develop vibrato-aware intonation analysis.

## 2026-12-04 | Dataset Metadata Update

**Reference Tuning:** A4 = 442 Hz

The orchestral audition recording was performed
using a reference tuning of A4 = 442 Hz.

The difference between A4 = 440 Hz and A4 = 442 Hz
is approximately 7.85 cents.

**Methodological Implications:**

- Fundamental frequency estimates remain unchanged.
- Relative vibrato rate and extent remain unchanged.
- Absolute intonation analysis must account for
  the recording's reference tuning.
- Future implementations should support
  configurable reference tuning.

## 2026-12-04 | Day 02

### Experiment 01: Preliminary Vibrato Analysis

**Objective:** Quantify pitch modulation in a
sustained note from a professional viola
performance recording.

**Dataset:** viola_audition_001.wav

**Reference Tuning:** A4 = 442 Hz

**Selected Segment:** 67.5–70.5 seconds

**Methodology:**

- Fundamental frequency estimation using pYIN
- Pitch grid resolution: 5 cents
- Median pitch centering
- Linear detrending
- FFT-based vibrato rate estimation
- Robust pitch extent using the 5th and 95th
  percentiles

**Preliminary Results:**

- Center MIDI pitch (A4 = 440 convention): 78.25
- Estimated center frequency: 750.8 Hz
- Candidate vibrato rate: 4.37 Hz
- Robust pitch extent: 25.00 cents
- Center pitch deviation relative to F♯5
  at A4 = 442 Hz: approximately +17.15 cents (using the unrounded median of approximately 750.752 Hz; note identity confirmed later in the musical case study)

**Research Limitations:**

- Pitch estimation accuracy remains unvalidated.
- Quantization may affect vibrato measurements.
- The selected segment represents a single note.
- Pitch deviation does not necessarily indicate
  an intonation error.

**Next Step:**
Validate vibrato measurements using synthetic
audio signals with known ground truth parameters.

### Experiment 02: Synthetic Vibrato Validation

**Objective:**
Evaluate the accuracy of pYIN-based vibrato
measurement using a synthetic audio signal
with known ground truth.

**Ground Truth Parameters:**

- Center frequency: 442 Hz
- Vibrato rate: 5 Hz
- Vibrato depth: +/-20 cents
- Peak-to-peak extent: 40 cents
- Duration: 5 seconds
- Original sample rate: 44100 Hz

**Analysis Parameters:**

- Analysis sample rate: 22050 Hz
- Frame length: 2048 samples
- Hop length: 128 samples
- Pitch grid resolution: 5 cents
- Boundary exclusion: 0.25 seconds at each end
- Evaluated frames: 775

**Results:**

- Estimated vibrato rate: 5.0013 Hz
- Absolute rate error: 0.0013 Hz
- Reference robust extent: 39.49 cents
- Estimated robust extent: 30.00 cents
- Absolute extent error: 9.49 cents
- Extent underestimation: 24.03%
- Mean signed pitch error: +1.32 cents
- Pitch RMSE: 4.72 cents

**Preliminary Observations:**
The dominant FFT peak was close to the known modulation rate under the tested condition, but the algorithm underestimated the extent of pitch modulation. The small numerical rate error does not establish millihertz measurement precision.

**Hypotheses:**
Pitch quantization and analysis window length
may contribute to the observed measurement errors.

**Limitations:**
Only one synthetic sinusoidal signal was tested.
The results cannot yet be generalized to real
viola recordings.

**Next Step:**
Conduct a controlled parameter comparison
to investigate the effects of frame length
and pitch grid resolution.

### Experiment 03: Parameter Optimization

**Date:** December 4, 2026

**Objective**

To investigate how analysis window length and pitch resolution affect the accuracy of vibrato measurements using the pYIN pitch estimation algorithm.

**Experimental Design**

A 3 × 2 factorial parameter comparison was conducted using three frame lengths (512, 1024, and 2048 samples) and two pitch resolutions (2 and 5 cents).

The same synthetic vibrato signal was used across all six conditions, with a center frequency of 442 Hz, a modulation rate of 5 Hz, and a modulation amplitude of ±20 cents.

The sampling rate, hop length, evaluation interval, and measurement procedures were held constant.

**Results**

All six configurations achieved 100% pitch tracking coverage, with 775 evaluated frames per condition.

The original configuration (T01) produced a pitch RMSE of 4.721 cents and a robust vibrato extent error of 9.491 cents.

Configuration T05, using a frame length of 1024 samples and a pitch resolution of 2 cents, achieved the lowest pitch RMSE of 2.907 cents, representing a 38.43% reduction relative to the baseline.

Configuration T02, using a frame length of 1024 samples and a pitch resolution of 5 cents, achieved a robust vibrato extent error of approximately 0.509 cents and a pitch RMSE of 3.335 cents.

All six configurations returned an estimated vibrato rate of approximately 5.00126 Hz.

| Configuration | Frame length (samples) | Grid (cents) | Pitch RMSE (cents) | Robust extent (cents) | Extent error (cents) |
| --- | ---: | ---: | ---: | ---: | ---: |
| T01 | 2048 | 5 | 4.721 | 30 | 9.491 |
| T02 | 1024 | 5 | 3.335 | 40 | 0.509 |
| T03 | 512 | 5 | 5.358 | 40 | 0.509 |
| T04 | 2048 | 2 | 4.684 | 26 | 13.491 |
| T05 | 1024 | 2 | 2.907 | 36 | 3.491 |
| T06 | 512 | 2 | 5.188 | 40 | 0.509 |

**Preliminary Findings**

- Shorter analysis windows did not consistently improve pitch estimation accuracy.
- A frame length of 1024 samples produced the lowest pitch RMSE at both tested pitch resolutions.
- Finer pitch resolution did not necessarily improve vibrato extent estimation.
- Parameter selection involves trade-offs between pitch accuracy, vibrato extent accuracy, and computational efficiency.

**Limitations**
The experiment was conducted using a single synthetic sinusoidal signal. The findings cannot yet be generalized to different pitches, vibrato rates, modulation amplitudes, or real bowed-string recordings.

The reported computational times are preliminary single-run measurements rather than repeated performance benchmarks.

**Next Steps**

Evaluate the baseline configuration and the two promising configurations, T02 and T05, using independent synthetic signals with varying vibrato characteristics.

**Generated Files**

- `04_Code/parameter_optimization.py`
- `05_Results/optimization_001.csv`
- `05_Results/optimization_curves_001.csv`
- `05_Results/optimization_001.png`

### Experiment 04: Independent Multi-Condition Validation

**Date:** December 4, 2026

**Objective**

To evaluate whether the parameter configurations identified in Experiment 03 generalize across different vibrato rates, modulation amplitudes, and fundamental frequencies.

**Experimental Design**

A total of 27 additional synthetic vibrato signals, with parameter combinations not used in the initial calibration, were generated using a full factorial combination of:

- Center frequencies: 220, 442, and 660 Hz
- Vibrato rates: 4, 6, and 8 Hz
- Modulation amplitudes: ±10, ±30, and ±50 cents

Three pYIN configurations were evaluated:

- T01: 2048 samples, 5-cent resolution
- T02: 1024 samples, 5-cent resolution
- T05: 1024 samples, 2-cent resolution

The experiment consisted of 81 analysis trials. All trials were successfully completed.

**Results**

The baseline configuration produced a mean pitch RMSE of 9.556 cents.

T02 reduced the mean pitch RMSE to 4.719 cents, representing a 50.62% reduction relative to the baseline.

T05 achieved the lowest mean pitch RMSE of 4.490 cents, representing a 53.01% reduction.

The mean vibrato extent error decreased from 25.538 cents in T01 to 6.541 cents in T02 and 6.650 cents in T05.

T02 achieved the largest reduction in mean vibrato extent error (74.39%).

All three configurations produced the same mean vibrato rate error of approximately 0.001512 Hz.

| Metric | T01 | T02 | T05 |
| --- | ---: | ---: | ---: |
| Mean pitch RMSE (cents) | 9.556 | 4.719 | 4.490 |
| SD of per-condition RMSE (cents) | 6.624 | 1.686 | 1.765 |
| Mean extent error (cents) | 25.538 | 6.541 | 6.650 |
| Mean signed pitch bias (cents) | +2.009 | +3.190 | +3.190 |
| Mean runtime (seconds; archived run) | 0.219 | 0.193 | 0.773 |
| Complete trials | 27/27 | 27/27 | 27/27 |

Retrospective condition-level check: T02 and T05 had lower RMSE than T01 in 22 and 23 of the 27 conditions, respectively. T05's four exceptions occurred at ±10 cents. Thus lower marginal means do not imply improvement in every individual condition.

**Key Findings**

1. The candidate configurations demonstrated lower marginal mean pitch RMSE at each tested level of vibrato rate, amplitude, and center frequency, but not in every individual condition.
2. The baseline configuration exhibited substantially greater pitch estimation errors at higher vibrato rates and wider modulation amplitudes.
3. T05 achieved the lowest overall mean pitch RMSE, while T02 provided slightly better vibrato extent estimation and shorter observed computation times.
4. Both candidate configurations exhibited greater positive mean pitch bias than the baseline, indicating that improvements in RMSE did not extend to every error metric.

**Interpretation**

The findings suggest that analysis window length plays an important role in tracking time-varying pitch modulation. Parameter selection involves trade-offs between temporal responsiveness, pitch estimation accuracy, vibrato extent accuracy, and computational efficiency.

**Limitations**

The evaluation was restricted to deterministic synthetic sinusoidal signals. Real bowed-string recordings contain more complex harmonic structures, noise, articulation changes, and nonstationary expressive gestures.

The test signals were generated directly at 22,050 Hz, whereas the earlier validation signal underwent resampling.

The results do not establish measurement accuracy on real musical recordings. Computational times should also be interpreted as preliminary observations rather than formal performance benchmarks.

**Next Steps**

Apply the baseline and candidate configurations to a real viola performance excerpt and investigate differences in estimated pitch trajectories and vibrato characteristics.

**Generated Files**

- 04_Code/independent_validation.py
- 05_Results/independent_validation_001.csv
- 05_Results/independent_validation_summary_001.csv
- 05_Results/independent_validation_001.png
- 05_Results/independent_sensitivity_001.png

### Experiment 05: Real-World Viola Performance Analysis

**Date:** December 4, 2026

**Objective**

To investigate how the baseline and candidate pitch estimation configurations influence the measurement of expressive pitch variation in a real viola performance.

**Audio Material**

A self-performed viola recording was used as the source material. A 32-second lyrical excerpt (65–97 seconds) was selected for comparative pitch tracking, with a three-second region (67.5–70.5 seconds) examined in greater detail.

The pitch representation was referenced to A4 = 442 Hz.

**Experimental Configurations**

- T01: Frame length 2048, pitch resolution 5 cents
- T02: Frame length 1024, pitch resolution 5 cents
- T05: Frame length 1024, pitch resolution 2 cents

**Results**

All three configurations successfully analyzed the selected performance excerpt.

Each configuration produced 5,513 frame-level records (517 within the selected local region), resulting in a total of 16,539 full-excerpt records. These are repeated estimates of the same recording, not independent performance samples.

Pitch tracking coverage across the full excerpt was 98.02%, 97.71%, and 97.62% for T01, T02, and T05, respectively.

All three configurations achieved 100% pitch tracking coverage within the selected three-second region.

The estimated candidate vibrato rate was approximately 4.373 Hz across all configurations.

The robust pitch extent increased from 25 cents in the baseline configuration to 30 cents in both candidate configurations, representing a 20% increase in the measured extent.

The median pitch centers were approximately 750.752 Hz for T01 and T02, and 751.186 Hz for T05. The 20% extent increase describes a change in the measured value, not an improvement in real-recording accuracy.

**Key Findings**

1. Candidate vibrato rate estimates remained consistent across the three configurations.
2. Shorter analysis windows produced larger estimates of local pitch extent.
3. The higher-resolution configuration provided finer pitch trajectory representation.
4. The candidate configurations exhibited slightly lower overall pitch tracking coverage than the baseline.
5. Real performance trajectories exhibited nonstationary pitch modulation, unlike the deterministic synthetic test signals.

**Interpretation**

The results demonstrate that computational parameter selection can influence the quantitative description of expressive pitch variation in musical performance.

These observations highlight the importance of methodological transparency when developing computational tools for performance analysis, music education, and expressive gesture modeling.

**Limitations**

No independent ground-truth pitch trajectory was available for the real performance recording. Therefore, differences between configurations cannot be interpreted as direct evidence of improved measurement accuracy.

The analysis was restricted to a single performer, one recording, and a selected local region.

Further investigation involving multiple performers, annotated musical excerpts, and independent reference measurements is necessary.

**Generated Files**

- 04_Code/real_performance_analysis.py
- 05_Results/real_performance_summary_001.csv
- 05_Results/real_performance_pitch_001.csv
- 05_Results/real_performance_001.png
- 05_Results/real_performance_vibrato_001.png
- 05_Results/real_performance_comparison_001.png

**Project Milestone**

Completion of the planned experimental phase of AuditionLab V0.1. The next phase will focus on research documentation, reproducibility, academic presentation, and preparation of the research portfolio.

### Experiment 06: Harmonic and Noise Robustness Validation

**Date:** December 4, 2026

**Objective**

To investigate whether the candidate pitch estimation configurations maintain their performance advantages under more complex synthetic acoustic conditions involving multiple harmonics and additive noise.

**Experimental Design**

A total of 36 synthetic signals were generated using a full factorial combination of:

- Center frequencies: 220, 442, and 660 Hz
- Harmonic counts: 1, 4, and 8
- Noise conditions: Clean, 40 dB, 20 dB, and 10 dB SNR

The vibrato rate and modulation amplitude were fixed at 6 Hz and ±30 cents, respectively.

Harmonic amplitudes followed a simplified inverse-harmonic-number decay model. Additive white Gaussian noise was generated using a fixed random seed of 2026.

Three pYIN configurations (T01, T02, and T05) were evaluated, resulting in 108 analysis trials.

**Results**

All 108 trials were successfully completed, with 100% pitch tracking coverage within the evaluated time interval.

The mean pitch RMSE values were:

- T01: 9.260 cents
- T02: 4.403 cents
- T05: 4.156 cents

Relative to the baseline, T02 and T05 reduced mean pitch RMSE by 52.45% and 55.12%, respectively.

The mean pitch extent errors were 23.642, 6.783, and 5.905 cents for T01, T02, and T05, respectively.

T05 achieved a 75.02% reduction in mean pitch extent error relative to the baseline.

| Metric | T01 | T02 | T05 |
| --- | ---: | ---: | ---: |
| Mean pitch RMSE (cents) | 9.260 | 4.403 | 4.156 |
| Mean extent error (cents) | 23.642 | 6.783 | 5.905 |
| Mean rate error (Hz) | 0.002200 | 0.001512 | 0.001512 |
| Mean signed pitch bias (cents) | +1.900 | +2.549 | +2.543 |
| Mean runtime (seconds) | 0.217 | 0.195 | 0.751 |
| Complete trials | 36/36 | 36/36 | 36/36 |

Retrospective condition-level check: both candidates had lower RMSE than T01 in 35 of 36 conditions. At 220 Hz, one harmonic and 10 dB SNR, RMSE was 14.404 cents for T01, 19.575 for T02 and 19.412 for T05. Complete pitch tracking does not guarantee accurate pitch tracking.

**Key Findings**

1. Both candidate configurations maintained lower marginal mean pitch RMSE at each tested harmonic count and noise level, with an individual counterexample noted above.
2. Increasing the number of harmonics was associated with lower mean pitch estimation error in the synthetic signal model.
3. Pitch estimation errors increased substantially at 10 dB SNR, indicating sensitivity to stronger additive noise.
4. T05 achieved the lowest overall mean pitch RMSE and pitch extent error.
5. T02 provided shorter observed computation times while maintaining relatively low estimation errors.
6. Both candidate configurations exhibited greater positive mean pitch bias than the baseline.

**Interpretation**

The findings extend the earlier pure sinusoidal validation by demonstrating that the candidate configurations retain their relative advantages under the tested harmonic-rich and noisy synthetic conditions.

The results also indicate that pitch estimation performance depends on acoustic signal characteristics, including harmonic structure and noise intensity.

**Limitations**

The harmonic model was simplified and was not derived from measured viola spectra.

Only additive white Gaussian noise was considered, with one noise realization per noisy condition. Vibrato rate and amplitude were fixed throughout this experiment. Three clean single-harmonic parameter combinations overlap Experiment 04; these grids are not fully disjoint evidence sets.

The results do not establish equivalent improvements in real-world bowed-string recordings or arbitrary acoustic environments.

**Generated Files**

- 04_Code/robustness_validation.py
- 05_Results/robustness_validation_001.csv
- 05_Results/robustness_summary_001.csv
- 05_Results/robustness_validation_001.png
- 05_Results/robustness_sensitivity_001.png

**Project Milestone**

Completion of the technical experimental phase of AuditionLab V0.1. Subsequent work will focus on score-informed musical interpretation, research documentation, reproducibility, and academic presentation.

### Musical Case Study 01: Shostakovich — Symphony No. 5

**Date:** December 4, 2026

**Repertoire**

Dmitri Shostakovich, Symphony No. 5 in D minor, Op. 47, Movement I, Rehearsal Figures 15–17.

**Score Source**

Wuxi Symphony Orchestra Audition Repertoire, p. 30.

**Recording and Analysis**

- Instrument: Viola
- Performer: Dana Zhou
- Tuning reference: A4 = 442 Hz
- Analysis interval: 65–97 seconds
- Local analysis interval: 67.5–70.5 seconds
- Selected sustained note: F♯5
- Reference frequency: 442 × 2^(9/12) ≈ 743.352 Hz (A4 = 442 Hz, twelve-tone equal temperament).
- Note identity confirmed by the performer.

**Performer's Expressive Intention**

My intention in performing the selected sustained note was to convey a sense of desolation and disillusionment, reflecting the coldness and indifference of the world.

Rather than adopting an overtly Romantic approach, I sought a cold, subdued tonal quality and a sense of emotional restraint.

**Performance Strategies**

To realize this expressive intention, I employed the following performance strategies:

- A relatively slow bow speed.
- Deliberate control of bow pressure.
- A cold and dark tonal quality.
- Avoidance of excessively Romantic expressivity.
- Variation in vibrato extent in response to the evolving emotional character of the phrase.
- Variation in vibrato rate according to the expressive development of the sustained note.

**Computational Observations**

All three evaluated pitch estimation configurations identified a candidate vibrato rate of approximately 4.373 Hz.

The robust pitch extent was 25 cents for the baseline configuration and 30 cents for both candidate configurations.

The extracted pitch trajectories exhibited nonstationary pitch modulation, including variations in oscillation extent and local pitch center.

**Musical Interpretation**

The sustained note was approached as an evolving expressive gesture rather than a static musical event.

The observed temporal variations in pitch modulation are compatible with the performer's stated intention to vary vibrato as part of the expressive development of the phrase. This does not establish an acoustic signature of the intended emotion.

This case study illustrates the potential of computational pitch analysis to describe selected acoustic dimensions of musical expression while preserving the importance of artistic intention and contextual interpretation.

**Limitations**

The present analysis does not establish a causal relationship between the measured pitch characteristics and the intended emotional expression.

Bow speed, bow pressure, and timbral characteristics were not directly quantified. Local variations in vibrato rate were not independently estimated.

The selected sustained note was identified as F♯5 by the performer. Exact measure-level alignment between the recording and the score remains to be verified.

No listener perception study was conducted.

**Future Research**

Future investigations may integrate pitch modulation, spectral characteristics, dynamics, articulation, bowing gestures, and listener perception into a multidimensional framework for computational analysis of expressive bowed-string performance.

Controlled recordings of the same musical passage under different expressive intentions may provide a foundation for investigating relationships between performance strategies, acoustic features, and perceived musical expression.

**Project Milestone**

Completion of the technical experiments and preliminary musical case study of AuditionLab V0.1.

### Research Audit & Report Completion

**Date:** December 4, 2026

**Objective**

Consolidate the research record and check consistency with the preliminary research report, source scripts, and archived numerical outputs.

**Data Provenance and Verification**

- The original `research_log.md` is retained separately as the historical record; this version removes the superseded duplicate musical case study and normalizes Markdown formatting. The performer's original stated artistic intention and performance strategies are retained.
- Numerical results were checked against the final `05_Results.zip` archive and the existing report. Separately uploaded independent-validation CSVs contain identical non-runtime fields but different runtime records. The archived run is used consistently for reported timings.
- The `04_Code.zip` archive contains 12 Python scripts. The code was syntax-checked and saved outputs were reviewed; the full experimental pipeline was not independently rerun in a fresh environment.
- The F♯5 reference at A4 = 442 Hz is 743.352 Hz. The estimated median offsets are +17.15 cents (T01/T02) and +18.15 cents (T05), rounded from the archived median frequencies. These are reference-relative estimates, not judgments of intonation quality or proof of deliberate pitch raising.

**Measurement and Counting Conventions**

- Pitch RMSE is calculated per test signal and averaged across matched conditions; it is not a pooled frame-level RMSE. Robust extent is P95 − P5, not theoretical peak-to-peak amplitude.
- Candidate rate is the dominant FFT peak in the restricted 3–9 Hz band, after linear detrending and Hann windowing with eightfold zero padding. Zero padding refines the sampled frequency grid but does not establish equivalent physical measurement precision.
- Coverage is the proportion of frames with finite F0 estimates; complete tracking is not proof of correct tracking.
- The parameter sweep includes six configurations on one calibration signal. The follow-up grids comprise 27 and 36 conditions, evaluated with three configurations each: 81 and 108 complete trials, respectively (189 combined). These are configuration-by-condition evaluations, not 189 independent musical performances. Three clean single-harmonic parameter combinations overlap the two grids. The real-recording comparison uses one performer and one recording.

**Software Environment**

The supplied `requirements.txt` records the following primary dependencies:

| Package | Recorded version |
| --- | --- |
| librosa | 1.0.1 |
| NumPy | 2.5.5 |
| SciPy | 1.18.1 |
| pandas | 3.1.1 |
| matplotlib | 3.11.2 |
| soundfile | 0.14.0 |

Python 3.12.10 was reported during setup; the current interpreter version should be confirmed with `python --version`. Dependency pins are recorded as supplied and have not been independently tested in a clean installation.

**Research Report**

*AuditionLab: Computational Analysis of Expressive Viola Performance — Pitch Estimation, Vibrato Measurement, and Acoustic Robustness* (v0.1, preliminary research report).

Report files:

- `AuditionLab_Research_Report.md`
- `AuditionLab_Research_Report.docx`
- `AuditionLab_Research_Report.pdf`
- `AuditionLab_Report_assets/` (report figures)

The report is a preliminary research artifact, not a peer-reviewed publication. Its findings support parameter comparisons within the tested synthetic signal families; real-recording accuracy and listener perception remain unvalidated.

**AI Assistance and Authorship**

ChatGPT assisted with code development, experimental design discussions, data checking, literature discovery, report drafting and formatting, and editorial consolidation of this log. The performer supplied the recording, executed the experiments, and provided the musical interpretation. The author should review and verify the final materials before submission or publication.

**Next Steps**

- Review and finalize the research report and confirm the current Python interpreter.
- Prepare a reproducible repository, README, and academic portfolio page.
- Confirm permission to distribute source audio and score materials before publishing; do not assume the audition score may be redistributed.
- Reserve further estimator comparisons, measure-level score alignment, local rate analysis, additional performer samples, bowing/timbre measurements and listener studies for future research.
---

## December 5, 2026 — Computational Reproducibility Test

### Objective

Verify whether the synthetic experimental workflow can be reproduced from the GitHub repository in a fresh Python environment.

### Procedure

- Downloaded the repository as a ZIP archive.
- Created a separate working directory: `AuditionLab_Repro_Test`.
- Created a new Python 3.12.10 virtual environment.
- Installed dependencies from `requirements.txt`.
- Verified package compatibility using `python -m pip check`.
- Executed all five synthetic workflow stages.
- Compared newly generated CSV results with archived experimental data.

### Results

| Experimental Stage | Result |
|---|---|
| Synthetic Ground Truth | Passed |
| Baseline Vibrato Validation | Passed |
| Parameter Optimization | 6/6 configurations reproduced |
| Independent Validation | 81/81 trials reproduced |
| Acoustic Robustness | 108/108 trials reproduced |

All non-runtime numerical results matched the archived experimental data. Runtime differences were observed between executions.

The reproduced acoustic robustness results retained a mean pitch RMSE reduction of 55.12% for T05 relative to T01.

### Limitations

The test was conducted by the original researcher on the same computer using a newly installed virtual environment.

Independent third-party and cross-platform reproduction remain future work. Real performance analysis was excluded because the original performance recording is not included in the repository.

### Research Status

The synthetic experimental workflow has been successfully reproduced under the tested conditions. The original archived results remain unchanged.

AI assistance was used to guide the reproduction procedure, compare output files, and prepare this documentation.
