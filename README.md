# Digital Twin – Precision Slide Scanner Positioning System

A software-based Digital Twin of a precision X-Y stage 
positioning system, simulating the core control architecture 
used in high-throughput slide scanners like MorphoLens.

## Project Overview

Medical slide scanners require sub-micron precision in 
X-Y stage positioning. This project simulates the complete 
control pipeline — from motor dynamics to sensor noise 
handling and fault detection.

## System Architecture
main.py
├── config/ # System parameters
├── models/ # DC Motor + Kalman Filter
├── controllers/ # PID Controller
├── simulation/ # X-axis, Y-axis, Trajectory
├── diagnostics/ # Fault Detection
└── visualization/ # Plotting & Graphs

## Features

- **PID Controller** — Closed-loop position control for X and Y axes
- **Kalman Filter** — Real-time sensor noise estimation
- **Disturbance Rejection** — PID recovery after external disturbance
- **Fault Detection** — 3-Sigma anomaly detection on sensor signals
- **Trajectory Planning** — MorphoLens-style zigzag scan path

## Results

| Module | Result |
|---|---|
| X-Axis Settling Time | ~1.1s |
| Y-Axis Settling Time | ~0.9s |
| Kalman Filter Noise Reduction | ~80% |
| Fault Detection Accuracy | 3-Sigma threshold |

## How to Run

```bash
pip install -r requirements.txt
python main.py
```

## Tech Stack

- Python 3.x
- NumPy, SciPy, Matplotlib

## Motivation

Inspired by Morphle Labs' MorphoLens slide scanner — 
this project simulates the precision positioning control 
system that enables fully digital pathology workflows.