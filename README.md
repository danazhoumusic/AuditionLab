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
