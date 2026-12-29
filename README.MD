# 🌊 The Meridian Operator

**A lightweight, unsupervised topological engine for detecting structural regime shifts in time series and text data.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

## 🎯 The Problem
Current methods for detecting changes in data (e.g., machinery faults, financial crashes, or thematic shifts in text) rely on magnitude-based thresholds (reactive) or heavy Machine Learning models (opaque, cloud-dependent, requiring labeled data). There is a lack of transparent, mathematically provable tools that can detect the *topological structure* of data changes in real-time on edge devices.

## 💡 The Solution
The **Meridian Operator** analyzes the balance of second-order inertias in a data sequence. Instead of measuring the *magnitude* of data points, it measures the *topological organization* of their increments. 

### Key Features:
*   **Unsupervised & Training-Free:** Establishes its own baseline dynamically. Zero labeled data required.
*   **Extreme Efficiency:** $O(N)$ time and space complexity. Designed to run on microcontrollers (Edge Computing).
*   **Mathematically Transparent:** Proven breakdown point of 0.5 (immune to 50% outliers) and satisfies Markov-type concentration inequalities.
*   **Domain Agnostic:** Works on numerical time series (vibrations, weather, finance) and linguistic sequences (stylometry).

📄 **[Research Proposals & Papers: The Topological Azimuth](docs/PROPOSAL_TOPOLOGICAL_AZIMUT.md)**

## 📊 Undeniable Preliminary Validations

The Meridian Operator has been tested across three completely different domains, proving its domain-agnostic nature. *(Note: Original console outputs and graph labels are in Spanish, reflecting real-world validation runs).*

### 1. Industrial Prognostics (NASA Bearing Dataset)
- **Result:** Detected structural degradation **8.0 days earlier** than classical Kurtosis methods.
- **Reliability:** **0 false alarms** in the baseline state.
- **Proof:** See `validation_outputs.log` and `assets/nasa_validation.png`.

### 2. Meteorological Vortex Detection
- **Result:** Identified the topological organization of a hurricane's structure **59 hours (2.5 days) before** the pressure reached its critical minimum.
- **Proof:** See `validation_outputs.log` and `assets/hurricane_detection.png`.

### 3. Digital Humanities (Stylometry)
- **Result:** Successfully distinguished stochastic linguistic noise from structured narrative signals. High-frequency filler words yielded a mean Meridian of **0.9251**, while structurally significant narrative terms (e.g., 'death', 'wafted') dropped to **< 0.50**, proving the algorithm detects narrative regimes that TF-IDF misses.
- **Proof:** See `validation_outputs.log` and `assets/frankenstein_regime.png`.

## 🚀 Quick Start
```python
import numpy as np
from meridian.core import calculate_meridian

# Example: Detecting a regime shift in a simple signal
# 1. Generate data: 100 points of noise, followed by 100 points of structured signal
noise = np.random.normal(0, 1, 100)
signal = 5 * np.sin(np.linspace(0, 10, 100)) + np.random.normal(0, 0.5, 100)
data = np.concatenate([noise, signal])

# 2. Calculate absolute increments
increments = np.abs(np.diff(data))

# 3. Apply the Meridian Operator
meridian_score, complexity = calculate_meridian(increments)

print(f"Meridian Score: {meridian_score:.4f}")
print(f"Complexity: {complexity:.4f}")
# A score significantly deviating from ~0.707 indicates a structural regime shift.
```

## 📖 Documentation & Theory
For the mathematical foundations,‍ proofs of the breakdown point,⁠ and concentration inequalities,︃ please refer to our upcoming technical whitepaper (link to be added).⁠

## 🤝 Contributing & License
This project is part of the Open Source ecosystem,︈ supported by the vision of transparent,⁯ edge-capable technology. 
Licensed under the **MIT License**.⁢ See `LICENSE` for details.

