# AuditionLab: Computational Analysis of Expressive Viola Performance

Pitch estimation, vibrato measurement, and acoustic robustness

Dana Zhou  |  December 2026  |  Version 0.2  |  Preliminary research report

### Abstract

Quantifying expressive pitch variation requires a distinction between musical gestures and the behavior of the measurement system. This study evaluates analysis frame length and pitch-grid resolution in pYIN using known synthetic frequency modulation and a self-performed viola excerpt. An initial six-configuration comparison identified two candidates with 1,024-sample frames at 22,050 Hz. Across 27 additional sinusoidal conditions (81 trials), the 2-cent candidate reduced mean pitch RMSE from 9.556 to 4.490 cents (53.01%). Across 36 harmonic/noise conditions (108 trials), it reduced mean RMSE from 9.260 to 4.156 cents (55.12%). Neither candidate improved every individual condition. In a Shostakovich Symphony No. 5 case study, all three configurations estimated a dominant local modulation rate of 4.373 Hz, while robust pitch extent differed from 25 to 30 cents. The results illustrate how estimator settings can affect descriptions of musical expression; accuracy on real recordings and listener perception remain unvalidated.

Keywords: fundamental frequency; pYIN; vibrato; viola; musical expression; acoustic robustness.

## 1. Introduction and related work

A sustained note in orchestral performance may contain intentional pitch motion, rather than a departure from a fixed target to be corrected. The practical motivation for AuditionLab is to develop analytical feedback that respects such motion. Before interpreting a pitch trajectory as expressive evidence, it is necessary to understand how the estimator itself changes its measured shape.

YIN uses a difference-function approach to estimate fundamental frequency [1]; pYIN extends it using probabilistic thresholding and temporal decoding [2]. This study uses the existing librosa implementation [3], not a newly proposed estimator. Research on violin vibrato has examined both frequency and amplitude modulation [4], while work on violin and viola performance has considered register and dynamics as contextual variables [5]. Studies of intended and perceived emotion further show why acoustic measures alone cannot determine musical meaning [6].

The study asks: (1) How do frame length and pitch-grid resolution affect recovery of known pitch modulation? (2) Do candidate settings retain lower errors under varied synthetic conditions? (3) How do those settings alter the description of a real expressive gesture?

## 2. Methodology

### 2.1 Signal model and evaluation protocol

Let f₀ be the center frequency, A the modulation amplitude in cents, r the modulation rate in Hz, and tₙ = n/Fₛ. The target pitch deviation and instantaneous frequency are defined as follows:

c(t) = A sin(2πrt)     ;     f(t) = f₀ · 2^(c(t)/1200)

The implemented discrete phase is φ[n] = (2π/Fₛ) Σⱼ f(tⱼ), for j = 0, …, n. The initial calibration uses x[n] = 0.5 sin(φ[n]); the harmonic/noise study uses a sum of sin(kφ[n])/k, normalized to RMS 0.2, plus Gaussian noise. Noise power is set to P_signal / 10^(SNR/10), with seed 2026. The cumulative-sum phase convention introduces a sample-scale alignment approximation; the analytical target is used at frame centers.

All main analyses use 22,050 Hz, hop length 128 samples (5.805 ms), a C3–E7 search range under standard note-to-frequency conversion, and pYIN with other arguments left at library defaults. Initial calibration audio was generated at 44,100 Hz, stored as 24-bit PCM, and resampled; later synthetic signals were generated at 22,050 Hz in memory. Synthetic evaluation excludes 0.25 s at either end of each 5 s signal (775 frames).

### 2.2 Measurement definitions

For each valid frame i, eᵢ = 1200 log₂(f̂ᵢ/f₀) − c(tᵢ). Pitch RMSE = √mean(eᵢ²); signed bias = mean(eᵢ). Robust extent E = P95(c) − P5(c), computed on each trajectory; extent error = |Ê − E|. This percentile range is not the same as theoretical peak-to-peak modulation (2A).

Rate is estimated from the dominant FFT magnitude in 3–9 Hz after linear detrending and Hann windowing, using eightfold zero padding. Absolute rate error compares that peak with r. Zero padding interpolates the frequency grid; it does not provide independent frequency information or justify millihertz measurement precision in arbitrary signals.

Coverage is the fraction of frames with finite F0. Full synthetic-trial metrics require complete tracking; comparisons use matched conditions where all configurations succeed. Mean RMSE is the arithmetic mean of per-signal RMSE values, not pooled frame RMSE. Results are descriptive, not inferential statistics.

### 2.3 Configuration selection

Table 1. Parameter settings for the initial sweep.

| Config. | Frame (samples) | Window (ms) | Grid (cents) |
| --- | --- | --- | --- |
| T01 | 2048 | 92.88 | 5 |
| T02 | 1024 | 46.44 | 5 |
| T03 | 512 | 23.22 | 5 |
| T04 | 2048 | 92.88 | 2 |
| T05 | 1024 | 46.44 | 2 |
| T06 | 512 | 23.22 | 2 |

## 3. Initial validation and parameter selection

The calibration signal centered at 442 Hz has a 5 Hz sinusoidal modulation with amplitude ±20 cents (40 cents theoretical peak-to-peak). On evaluated frames, the reference robust extent is 39.491 cents. T01 estimated 30 cents, underestimating this reference by 24.03%; its pitch RMSE was 4.721 cents and signed bias +1.321 cents. The dominant FFT peak was 5.00126 Hz.

![Figure 1. An 0.8 s interval from the calibration data. The dashed line is the known target; colored trajectories are measured outputs from the same input.](AuditionLab_Report_assets/fig1_calibration.png)
Figure 1. An 0.8 s interval from the calibration data. The dashed line is the known target; colored trajectories are measured outputs from the same input.

A 3 × 2 parameter sweep examined frame lengths of 512, 1,024 and 2,048 samples and grid spacing of 2 or 5 cents. All six trials produced complete pitch tracking. Results are given in Table 2.

Table 2. Calibration results across six configurations.

| Config. | RMSE (¢) | Extent (¢) | Extent error (¢) | Bias (¢) |
| --- | --- | --- | --- | --- |
| T01 | 4.721 | 30 | 9.491 | +1.321 |
| T02 | 3.335 | 40 | 0.509 | +2.579 |
| T03 | 5.358 | 40 | 0.509 | +4.869 |
| T04 | 4.684 | 26 | 13.491 | +1.420 |
| T05 | 2.907 | 36 | 3.491 | +2.481 |
| T06 | 5.188 | 40 | 0.509 | +4.863 |

T05 minimized RMSE (38.43% lower than T01); T02 combined low RMSE with a smaller extent error. Both 1,024-sample configurations were carried forward as candidates. The 512-sample configurations performed less well on RMSE, while finer grid spacing at 2,048 samples increased extent error. The results motivate a trade-off rather than a universal preference for smaller frames or finer grids.

A plausible explanation for the baseline extent underestimation is that a 92.88 ms frame spans nearly half of the 200 ms modulation period. However, the pYIN estimator is not a simple moving average; the contribution of windowing, candidate selection and decoding was not separately isolated.

## 4. Multi-condition synthetic evaluation

The follow-up factorial grid contains three center frequencies (220, 442, 660 Hz), three rates (4, 6, 8 Hz), and three amplitudes (±10, ±30, ±50 cents). T01, T02 and T05 are evaluated on each of the 27 new parameter combinations. All 81 trials returned finite estimates for all 775 evaluated frames.

Table 3. Multi-condition evaluation across 27 signals.

| Metric (mean unless noted) | T01 | T02 | T05 |
| --- | --- | --- | --- |
| Pitch RMSE (¢) | 9.556 | 4.719 | 4.490 |
| RMSE SD across signals (¢) | 6.624 | 1.686 | 1.765 |
| Extent error (¢) | 25.538 | 6.541 | 6.650 |
| Rate error (Hz) | 0.001512 | 0.001512 | 0.001512 |
| Signed bias (¢) | +2.009 | +3.190 | +3.190 |
| Runtime (s), archived run | 0.219 | 0.193 | 0.773 |
| Complete trials | 27/27 | 27/27 | 27/27 |

![Figure 2. Marginal means across the other two factors, recomputed from the 81 trial records. All panels share the same vertical scale.](AuditionLab_Report_assets/fig2_independent.png)
Figure 2. Marginal means across the other two factors, recomputed from the 81 trial records. All panels share the same vertical scale.

Relative to T01, T02 and T05 reduced mean pitch RMSE by 50.62% and 53.01%; mean extent errors fell by 74.39% and 73.96%. T05 had lower RMSE than T02 for all 27 tested conditions, but it beat T01 in only 23; T02 beat T01 in 22. All four T05 exceptions occurred at ±10 cents, where the baseline’s smoothing may be less detrimental. At 8 Hz, T05 reduced marginal mean RMSE from 14.376 to 5.582 cents.

These gains coexist with a larger positive mean pitch bias. The equal rate errors reflect the shared FFT grid and dominant-peak choices. The archived single-run timings suggest T02 as a lower-cost option, but no repeated timing benchmark was performed.

## 5. Harmonic and noise robustness

A second controlled grid examines 220, 442 and 660 Hz centers; 1, 4 or 8 harmonics; and clean, 40, 20 or 10 dB SNR conditions. Rate and amplitude are fixed at 6 Hz and ±30 cents. Each of 36 conditions is analyzed by all three configurations with identical input within a condition. All 108 trials achieved complete tracking. Three clean single-harmonic parameter combinations overlap the preceding grid, so the two sets should not be represented as disjoint independent evidence.

Table 4. Acoustic robustness results across 36 conditions.

| Metric (mean) | T01 | T02 | T05 |
| --- | --- | --- | --- |
| Pitch RMSE (¢) | 9.260 | 4.403 | 4.156 |
| Extent error (¢) | 23.642 | 6.783 | 5.905 |
| Rate error (Hz) | 0.002200 | 0.001512 | 0.001512 |
| Signed bias (¢) | +1.900 | +2.549 | +2.543 |
| Runtime (s) | 0.217 | 0.195 | 0.751 |
| Complete trials | 36/36 | 36/36 | 36/36 |

![Figure 3. Mean RMSE by harmonic count and noise level, averaged over the remaining factors.](AuditionLab_Report_assets/fig3_robustness.png)
Figure 3. Mean RMSE by harmonic count and noise level, averaged over the remaining factors.

T05 reduced mean RMSE by 55.12% and mean extent error by 75.02% relative to T01. The candidates had lower RMSE than T01 in 35 of 36 conditions each. More harmonics were associated with lower marginal mean error in this particular synthesis model. At 10 dB, T05’s mean RMSE rose to 7.007 cents, versus 3.136 cents in the clean conditions.

A counterexample is the 220 Hz, single-harmonic, 10 dB condition: RMSE was 14.404 cents for T01, 19.575 for T02 and 19.412 for T05. Complete tracking therefore does not guarantee accurate tracking. The simplified harmonic envelope and one noise realization per noisy condition limit generalization; this is not a physical model of viola radiation or bow noise.

## 6. Musical case study: Shostakovich

Material: Shostakovich, Symphony No. 5 in D minor, Op. 47, first movement, rehearsal figures 15–17 (viola audition part [7]). The score contains a soft, expressive entry (p espress.) and sustained writing. A 32-second region (65–97 s) from a self-performed audition recording was analyzed, with a three-second F♯5 region (67.5–70.5 s) identified by the performer. Exact measure-to-time alignment has not been independently established.

![Figure 4. Full excerpt pitch estimates (top; shaded region marks local analysis) and median-centered local trajectories (bottom). Gaps indicate missing F0 estimates.](AuditionLab_Report_assets/fig4_performance.png)
Figure 4. Full excerpt pitch estimates (top; shaded region marks local analysis) and median-centered local trajectories (bottom). Gaps indicate missing F0 estimates.

Table 5. Measurements from the real performance excerpt.

| Metric | T01 | T02 | T05 |
| --- | --- | --- | --- |
| Excerpt coverage (%) | 98.02 | 97.71 | 97.62 |
| Local coverage (%) | 100 | 100 | 100 |
| Median F0 (Hz) | 750.752 | 750.752 | 751.186 |
| Candidate rate (Hz) | 4.373 | 4.373 | 4.373 |
| Robust extent (¢) | 25 | 30 | 30 |
| Center offset (¢, A442 ET) | +17.15 | +17.15 | +18.15 |

Each configuration yields 5,513 full-excerpt frames and 517 local frames. Using equal temperament at A4 = 442 Hz, F♯5 is 442 × 2^(9/12) = 743.352 Hz. The offsets above describe estimator-derived median pitch relative to that reference; they are not evidence of an intonation error or of deliberate pitch raising. The measured extent increases 20% in the candidates, not a 20% accuracy improvement.

## 7. Interpretation, limitations and future work

### 7.1 Performer perspective

The performer describes the intended character of the sustained F♯ as desolation and disillusionment, evoking the coldness and indifference of the world. The reported strategies are a cold, subdued tone, relatively slow bow speed, controlled bow pressure, avoidance of overly Romantic expression, and changes in vibrato rate and extent as the phrase develops. This is a retrospective account of artistic intention, not an experimental emotion label or a claim about the composer’s intentions.

The local pitch trajectories show visible changes in oscillation depth and pitch center over time. A comparatively weak oscillation near the start gives way to more pronounced cycles and a weaker ending. This is compatible with a changing expressive gesture, but the current global FFT estimate cannot quantify local changes in vibrato rate. Bow speed, bow force and timbre were not measured. No listener study establishes whether listeners perceive the intended character.

### 7.2 Methodological implications

Both follow-up grids support the choice of 1,024-sample frames for lower mean error within the tested signal families. The finer grid generally improves RMSE modestly relative to T02, but adds computation and does not consistently improve extent estimation. The real recording shows a similar change in measured extent, alongside slightly reduced overall coverage. Without independent ground truth it cannot establish which real-data estimate is more accurate.

The design evaluates an existing algorithm’s parameters, not a new algorithm or a comprehensive benchmark. Synthetic signals are deterministic apart from seeded noise, contain no instrument-specific measured envelope, and exclude realistic transients, reverberation and polyphony. No comparison with a second estimator was undertaken. A finite pitch estimate may still be wrong; the restricted FFT search can select a peak even in weak modulation, and rate precision is limited by the short analysis interval. No inferential test or independent performer sample is available.

### 7.3 Future research

A next stage would record multiple performances of an identical passage under different stated expressive intentions, align notes to score annotations, and compare pitch estimates against an independent reference or alternative estimator. Repeated noise realizations, more realistic harmonic envelopes, and measurements of local rate and extent would strengthen acoustic validation. Dynamics, spectral features and measured bowing gestures could then be integrated with listener ratings to separate intention, acoustic realization and perceived expression. For audition feedback, such work should support interpretation rather than impose a universal numerical ideal.

### 8. Conclusion

AuditionLab v0.1 demonstrates a performer-centered workflow for evaluating the measurement of pitch modulation. Its principal contribution is a controlled, documented comparison of pYIN settings across synthetic conditions and a musically contextualized real recording. The results motivate transparent parameter choices and cautious interpretation of computational descriptions of expressive performance.

## 9. Reproducibility and references

The archived code contains 12 Python scripts. The main experimental sequence is synthetic_vibrato.py → vibrato_validation.py → parameter_optimization.py → independent_validation.py → real_performance_analysis.py → robustness_validation.py. Run from the AuditionLab project root with 02_Audio and 05_Results present. The first script generates the calibration WAV and reference CSV; real_performance_analysis.py requires viola_audition_001.wav. Results and plots are written to 05_Results. Close plotting windows before advancing to another script.

The supplied requirements.txt records librosa 1.0.1, NumPy 2.5.5, SciPy 1.18.1, pandas 3.1.1, matplotlib 3.11.2 and soundfile 0.14.0. On December 5, 2026, the researcher installed the recorded dependencies in a fresh Python 3.12.10 virtual environment on the original Mac using a downloaded repository snapshot. The dependency check (python -m pip check) reported no broken requirements.

Data provenance and reproducibility: Tables and figures use the archived 05_Results data. The December 5 rerun completed synthetic generation, baseline validation, six parameter configurations, 81 multi-condition trials and 108 robustness trials. All non-runtime values in the eight compared CSV files matched the archive; timings differed. This is a same-researcher, same-machine test, not independent or cross-platform reproduction. Real-performance analysis was excluded. The original recording and score are not distributed in the repository; access is subject to applicable permissions.

AI assistance: ChatGPT provided substantial assistance with Python code development, experimental design discussions, data checking, literature discovery, and drafting and formatting this report. The researcher supplied the original performance recording, ran the experiments and reproducibility tests, and provided the musical interpretation and practical research motivation. This is a preliminary, non-peer-reviewed report.

### References

[1] de Cheveigné, A., & Kawahara, H. (2002). YIN, a fundamental frequency estimator for speech and music. Journal of the Acoustical Society of America, 111, 1917–1930. https://doi.org/10.1121/1.1458024

[2] Mauch, M., & Dixon, S. (2014). pYIN: A fundamental frequency estimator using probabilistic threshold distributions. IEEE ICASSP, 659–663. https://doi.org/10.1109/ICASSP.2014.6853678

[3] McFee, B., Raffel, C., Liang, D., Ellis, D. P. W., McVicar, M., Battenberg, E., & Nieto, O. (2015). librosa: Audio and music signal analysis in Python. Proceedings of the 14th Python in Science Conference. https://doi.org/10.25080/majora-7b98e3ed-003

[4] Mellody, M., & Wakefield, G. H. (2000). The time-frequency characteristics of violin vibrato: Modal distribution analysis and synthesis. Journal of the Acoustical Society of America, 107, 598–611. https://doi.org/10.1121/1.428326

[5] MacLeod, R. B. (2008). Influences of dynamic level and pitch register on the vibrato rates and widths of violin and viola players. Journal of Research in Music Education, 56(1), 43–54. https://doi.org/10.1177/0022429408323070

[6] Gabrielsson, A., & Juslin, P. N. (1996). Emotional expression in music performance: Between the performer’s intention and the listener’s experience. Psychology of Music, 24(1), 68–91. https://doi.org/10.1177/0305735696241007

[7] Wuxi Symphony Orchestra. (2023). Principal & associate principal viola audition repertoire (p. 30), Shostakovich Symphony No. 5 excerpt. Audition materials supplied by the performer.
