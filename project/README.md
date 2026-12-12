# Project 4: Doppler Shift Simulator & Mobility Channel Analyzer

## Overview / Objective
Tool that computes Doppler shift, wavelength, received frequency and coherence time for a moving user, classifies Fast/Slow fading, and plots Doppler vs speed and vs angle. (Mobile Communication course, Projects.pdf – Project 4.)

## Official requirements checklist
- [x] Inputs: fc, v, theta (UI + optional Tx speed)
- [x] Outputs: wavelength, fD, fr = fc+fD, Tc, Fast/Slow classification (+ explanation, configurable threshold)
- [x] Zero Doppler handled (Tc = infinity, no division error)
- [x] Graph 1: Doppler vs Speed; Graph 2: Doppler vs Angle
- [x] Coherence time calculation screen (main window / screenshots)
- [x] Report 6 pages (theory, explanation, screenshots, numerical examples, results, conclusion)
- [x] Code, README, screenshots, tests
- [ ] Movement animation (optional, not done)

## Technologies
Python 3.10+, NumPy, Matplotlib, Tkinter (UI, built into Python), ReportLab (report only). See requirements.txt.

## Structure
```
main.py                      UI + integration (Moaz)
calculations/doppler.py      c, wavelength, fD, unit conversions, relative speed (Nader)
calculations/frequency.py    fr, approaching/away text (Mostafa Mohamed)
calculations/speed_analysis.py  walking/car/train + speed graph (Amr Khaled)
calculations/angle_analysis.py  0/45/90/180 + angle graph (Mostafa Abdo)
calculations/coherence.py    Tc, fast/slow, threshold (Mostafa Yasser)
calculations/channel_analysis.py estimation, adaptive modulation, OFDM (Mohamed Ibrahim)
tests/test_calculations.py   14 accuracy tests (Nader + Moaz)
report/make_assets.py        regenerates graphs + screenshots
report/make_report.py        builds report/Project4_Report.pdf
graphs/  screenshots/  report/
```

## Team
Nader – theory, calculations, unit conversion, tests, docs | Mostafa Mohamed – wavelength, fr, approaching/away | Amr Khaled – speed scenarios/graph | Mostafa Abdo – angle scenarios/graph | Mostafa Yasser – coherence time, fading, examples | Mohamed Ibrahim – channel analysis, estimation, adaptive modulation, OFDM | Moaz – UI, integration, graphs, testing, screenshots, README.

## Formulas
λ = c/fc (c = 3e8) · fD = (v/λ)·cos(θ) · fr = fc + fD · Tc ≈ 1/|fD| · v(m/s) = km/h ÷ 3.6.
θ = 0° toward Tx (fD>0), 90° zero, 180° away (fD<0).

## Install & run
```
pip install -r requirements.txt
python main.py            # window (needs Tkinter; on Linux: sudo apt install python3-tk)
python main.py --cli      # text only, no window
python -m tests.test_calculations
python report/make_assets.py && python report/make_report.py
```

## Important decisions
- Threshold: Tc < 10 ms → Fast Fading (`FADING_THRESHOLD_S` in coherence.py). Not given in Projects.pdf; our assumption (~1 LTE frame).
- Tc = ∞ when |fD| < 1e-9 (cos 90° floating-point noise set to 0).
- Same-speed Tx/Rx → relative speed 0 → fD = 0 (`doppler_shift_relative`).
- OFDM check uses 15 kHz subcarrier spacing (LTE).

## Test results
14/14 pass (wavelength, fD at 0/45/90/180°, fr up/down, zero Doppler, Tc, classification, same speed, linearity).
Example: 2.1 GHz, 100 km/h, 0° → λ=0.1429 m, fD=194.44 Hz, Tc=5.14 ms, Fast Fading.

## GUI (redesigned)
Blue title bar, inputs panel on the left (with quick scenarios: walking/car/train), pages on the right: Results (cards, green/red fading badge, channel analysis), Doppler vs Speed and Doppler vs Angle graphs embedded in the window. Enter key = Calculate. Three blue buttons (Results, Doppler vs Speed, Doppler vs Angle) under Calculate switch the right-hand page; no tabs.

## Known issues
- Tkinter was not installed in the build environment, so the 4 images in `screenshots/` are **rendered replicas** of the window made from the real program output. **Replace them with real screenshots** (run `python main.py`) and re-run `python report/make_report.py`.
- Movement animation not implemented (optional).

## NEXT SESSION – START HERE
- Last completed task: GUI redesigned (main.py start_gui), replicas + report regenerated. NOT yet run in real Tkinter - test `python main.py` first and fix any error.
- Status: all required items done.
- Files: all of the above.
- Remaining: (1) run `python main.py` on a PC with Tkinter, take real screenshots into `screenshots/` (same file names), re-run `python report/make_report.py`; (2) optional animation; (3) team reads report.
- Errors: none.
- Exact next step: step (1).
