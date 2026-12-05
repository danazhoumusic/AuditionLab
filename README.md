# AuditionLab

### Computational Analysis of Expressive Bowed-String Performance

**Researcher:** Dana Zhou  
**Project initiated:** November 2026  
**Status:** Exploratory Research | Version 0.1

## Project Overview

AuditionLab is an exploratory computational music research project investigating expressive bowed-string performance through pitch estimation, vibrato analysis, and acoustic robustness, with viola as an initial case study.

The project brings together instrumental performance, music acoustics, digital signal processing, and computational analysis to explore how measurable acoustic features relate to expressive musical decisions.

## Research Motivation

Expressive performance involves subtle variations in pitch, vibrato, dynamics, articulation, and tone color. Reliable computational measurement of these features is an important foundation for understanding musical expression.

AuditionLab explores the relationship between algorithmic measurement and artistic interpretation from the perspective of a professional string performer.

## Research Questions

- How accurately can existing pitch estimation algorithms measure vibrato?
- How do analysis parameters affect the measurement of expressive pitch variation?
- How robust are these measurements under different acoustic conditions?
- How can computational analysis support musical interpretation and instrumental practice?

## Methodology

The current research workflow includes:

- Audio waveform analysis
- RMS dynamics analysis
- STFT spectrogram analysis
- Fundamental frequency estimation using pYIN
- Vibrato rate and extent measurement
- Synthetic signal generation with known ground truth
- Parameter optimization
- Multi-condition validation
- Harmonic and noise robustness testing
- Real-world viola performance analysis

## Musical Case Study

The initial musical case study examines an expressive viola excerpt from Dmitri Shostakovich's Symphony No. 5 in D minor, Op. 47, Movement I.

The analysis explores how computational measurements of pitch and vibrato can complement performer-informed musical interpretation.

## Technical Environment

- Python
- NumPy
- SciPy
- librosa
- pandas
- Matplotlib
- SoundFile
- Visual Studio Code
## Experimental Results

### Synthetic Validation

The initial calibration used a synthetic signal centered at 442 Hz, with a known vibrato rate of 5 Hz and a modulation amplitude of ±20 cents.

The baseline configuration accurately recovered the dominant modulation rate but underestimated robust pitch extent by approximately 24%.

### Parameter Comparison

Three representative configurations were evaluated:

| Configuration | Frame Length | Pitch Resolution |
|---|---:|---:|
| T01 (Baseline) | 2048 samples | 5 cents |
| T02 | 1024 samples | 5 cents |
| T05 | 1024 samples | 2 cents |

### Multi-Condition Evaluation

| Experiment | T01 RMSE | T02 RMSE | T05 RMSE |
|---|---:|---:|---:|
| Initial calibration | 4.721 | 3.335 | 2.907 |
| Independent validation | 9.556 | 4.719 | 4.490 |
| Harmonic and noise robustness | 9.260 | 4.403 | 4.156 |

All RMSE values are expressed in cents.

Compared with the baseline configuration, T05 reduced mean pitch estimation RMSE by:

- 38.43% in the initial calibration
- 53.01% across 27 additional synthetic conditions (81 trials)
- 55.12% across 36 harmonic and noise conditions (108 trials)

These results describe performance under the tested synthetic conditions. They do not establish equivalent accuracy improvements in real instrumental recordings.

Neither candidate improved every individual test condition.

### Independent Validation

![Independent validation](05_Results/independent_validation_001.png)

### Acoustic Robustness

![Harmonic and noise robustness](05_Results/robustness_validation_001.png)

### Real Performance Analysis

The initial viola case study compared pitch and vibrato measurements across three estimator configurations.

| Configuration | Candidate Vibrato Rate | Robust Pitch Extent |
|---|---:|---:|
| T01 | 4.373 Hz | 25 cents |
| T02 | 4.373 Hz | 30 cents |
| T05 | 4.373 Hz | 30 cents |

The results illustrate how algorithmic settings can influence the measured characteristics of the same expressive musical gesture.

![Real performance comparison](05_Results/real_performance_comparison_001.png)

## Repository Structure

- `02_Audio/` — Synthetic validation audio
- `04_Code/` — Python research and analysis scripts
- `05_Results/` — Experimental data and visualizations
- `06_Documentation/` — Research documentation
- `requirements.txt` — Recorded Python dependencies
- `README.md` — Project overview

## Research Documentation

- [Preliminary Research Report (PDF)](06_Documentation/Research_Report/AuditionLab_Research_Report.pdf)
- [Research Report (Markdown)](06_Documentation/Research_Report/AuditionLab_Research_Report.md)
- [Research Log](06_Documentation/research_log.md)
- [Research Code](04_Code/)
- [Experimental Results](05_Results/)

The preliminary report is an AI-assisted research document and has not been peer reviewed.

## Installation and Reproducibility

### Environment

The original experiments were conducted using Python 3.12.10.

From the repository root, create a virtual environment and install the recorded dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Synthetic Experimental Workflow

Run the following scripts in sequence from the repository root:

```bash
python 04_Code/synthetic_vibrato.py
python 04_Code/vibrato_validation.py
python 04_Code/parameter_optimization.py
python 04_Code/independent_validation.py
python 04_Code/robustness_validation.py
```

Close each Matplotlib figure window to allow the corresponding script to finish.

The scripts save experimental outputs in the `05_Results/` directory. Existing output files may be overwritten, so reproduction should be performed in a separate working copy.

### Real Performance Workflow

```bash
python 04_Code/real_performance_analysis.py
```

This analysis requires the original `viola_audition_001.wav` recording in the `02_Audio/` directory.

The original performance recording and score materials are not distributed in the current repository.

### Reproducibility Status

On December 5, 2026, the synthetic experimental workflow was successfully reproduced from a downloaded GitHub repository snapshot in a newly created Python 3.12.10 virtual environment on the original researcher's Mac.

All five synthetic workflow stages were completed:

- Synthetic signal generation
- Baseline vibrato validation
- Parameter optimization (6 configurations)
- Independent validation (81 trials)
- Acoustic robustness validation (108 trials)

All non-runtime numerical results in the reproduced CSV files matched the archived experimental results. Runtime measurements varied between executions, as expected.

This establishes computational reproducibility of the tested synthetic workflow on the same machine in a fresh software environment.

Cross-platform reproducibility and independent third-party reproduction have not yet been established. The real performance analysis was excluded from this test because the original recording is not distributed with the repository.


## Research Limitations

The current project is preliminary and does not claim to introduce a novel pitch estimation algorithm.

Synthetic validation provides controlled reference conditions, while real-world performance recordings do not provide independently verified instantaneous pitch ground truth.

Acoustic measurements should not be interpreted as direct measurements of musical emotion or artistic quality.

## Future Directions

- Extension to other bowed-string instruments
- Note-level expressive performance analysis
- Score-informed audio analysis
- Timbre and articulation analysis
- Interactive research visualization
- Computational tools for orchestral audition preparation
- Music education and performance feedback applications

## AI Assistance

Generative AI was used to assist with programming, experimental design discussions, data checking, literature discovery, and research documentation.

The researcher provided the original performance recording, executed the experiments, and contributed the performer-informed musical interpretation.

This project represents an ongoing AI-assisted exploration of computational music research.

## Author

**Dana Zhou**

Violinist, violist, music educator, and composer exploring the intersection of musical performance, acoustics, and computational technology.

---

AuditionLab | Established November 2026
