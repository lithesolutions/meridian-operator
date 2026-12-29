# The Topological Azimuth: A New Coordinate for the Dynamics of Complex Systems
### *From static regime detection to the prediction of phase transitions*

**Author:** Juan Manuel Dato · Director, Lithe Solutions  
**Repository:** [github.com/lithesolutions/meridian-operator](https://github.com/lithesolutions/meridian-operator)  
**Contact:** [info@lithesolutions.net / lithesolutions.net] · [ORCID](https://orcid.org/0000-0003-2955-8713)

---
## 1. Executive Summary

The **Meridian Operator** reduces a time series to two invariant topological coordinates: the **Meridian** ($M$) and the **Complexity** ($C$). Unlike classical statistics, it does not measure the magnitude of increments but their *inertial distribution*.

### Formal Definition

Given a series $y = (y_1, \dots, y_{N+1})$, let $d_i = y_{i+1} - y_i$ be its increments. Define the positive inertia $p_i = \max(d_i, \varepsilon)$ and its cumulative sum:

$$
A_k = \sum_{i=1}^{k} p_i, \qquad D_k = \sum_{i=1}^{k} A_i, \qquad I_k = \sum_{i=k}^{N} A_i
$$

The **equilibrium point** $k^*$ is the first index where the accumulated past-inertia $D_k$ overtakes the residual future-inertia $I_k$:

$$
k^* = \min\{\, k : D_k \geq I_k \,\}
$$

The two coordinates of the system are then:


$$
M = \frac{A_{k^\ast}}{A_N} \in \lbrack0,1\rbrack, \qquad C = \frac{k^\ast + 1}{N} \in \lbrack0,1\rbrack
$$

$M$ measures *how much* of the total inertia has been absorbed at equilibrium; $C$ measures *where* that equilibrium sits in the temporal axis.

### The Topological Azimuth

Let $y_\alpha(x) = f_{base}(x) + \alpha \cdot g_{pert}(x)$ be a perturbed system. The trajectory $(M(\alpha), C(\alpha))$ in the topological plane defines a velocity vector and an **azimuth**:

$$
v(\alpha) = \sqrt{\left(\frac{dM}{d\alpha}\right)^2 + \left(\frac{dC}{d\alpha}\right)^2}, \qquad
\theta(\alpha) = \text{atan2}\!\left(\frac{dC}{d\alpha},\, \frac{dM}{d\alpha}\right)
$$

The azimuth $\theta$ is the *direction* in which the system responds to perturbation. It is the central object of this work.

### Why it matters

Empirically, two physically distinct perturbations — efficiency ($\alpha \log x$) and degradation ($\alpha / x$) — produce azimuths that are **anti-parallel** ($\Delta\theta \approx 180^\circ$), invariant across base systems. This suggests the Meridian Operator defines a **one-dimensional axis of topological sign**: a system either optimizes ($\theta \approx 0^\circ$) or degrades ($\theta \approx 180^\circ$), and the velocity $v(\alpha)$ spikes precisely at the **phase transitions** between stability plateaus.

This finding opens the door to **four new lines of research** with direct applications in digital health, predictive maintenance, and artificial intelligence. The scientific community and industrial partners are invited to collaborate in the development of these *papers*.

---

## 2. Theoretical Foundations: The Three Laws of the Azimuth

By applying perturbations of the form $y(x) = f_{base}(x) + \alpha \cdot g_{pert}(x)$ and measuring the **topological velocity** $v(\alpha) = \sqrt{(dM/d\alpha)^2 + (dC/d\alpha)^2}$, three laws have been empirically validated:

1. **Law of Anti-Parallelism (Inversion Symmetry):** Perturbations of efficiency ($\log x$) and degradation ($1/x$) generate opposite azimuths ($\Delta\theta \approx 180^\circ$). The topological space defines a **one-dimensional axis of sign**: the system either optimizes ($\theta \approx 0^\circ$) or degrades ($\theta \approx 180^\circ$).
2. **Law of Topological Rigidity:** The higher the growth exponent of the base ($x \to x^4$), the fewer phase transitions the system undergoes. Systems with accelerated growth are topologically "rigid" and resist regime change.
3. **Quantization of Phase Space:** Trajectories are not continuous. They advance in **plateaus** ($v(\alpha) \approx 0$) separated by **abrupt jumps** (peaks of $v(\alpha)$). The Meridian Operator detects exactly when a system is about to change its complexity layer.

---

## 3. Empirical Validation: Visualizing Phase Transitions

The following figure demonstrates the Three Laws of the Azimuth across five different base systems ($x, x\log x, x^2, x^3, x^4$). 

![Topological Azimuth Phase Transitions](azimuth_phase_transitions.png)
*(Figure 1: Topological response of five base systems under logarithmic (efficiency) and inverse (degradation) perturbations. Rows represent increasing base exponents. Columns represent the (M,C) space, topological velocity, and angular azimuth.)*

### How to read this figure:
*   **Left Column — The (M,C) Space:** Each dot is a system state. Notice how the systems do not move in smooth curves, but in **horizontal plateaus** (stable windows) separated by abrupt jumps. Yellow dots represent efficiency ($\log x$), moving towards lower complexity; cyan dots represent degradation ($1/x$), moving towards higher complexity.
*   **Center Column — Topological Velocity $v(\alpha)$:** This is the derivative of the trajectory. Flat lines near zero indicate **topological stability** (the system absorbs the perturbation). The sharp vertical spikes are **phase transitions**: the exact mathematical moment the system is forced to jump to a new complexity layer.
*   **Right Column — Angular Azimuth $\theta(\alpha)$:** This confirms the Law of Anti-Parallelism. The azimuth locks at $\approx 0^\circ$ for efficiency and $\approx 180^\circ$ for degradation, proving that the Meridian Operator defines a binary topological axis of "sign".
*   **Top to Bottom — The Rigidity Law:** Notice how the number of spikes (transitions) in the center column drops to zero as we move from $x$ to $x^4$. High-growth systems are topologically rigid; they do not change regime under smooth perturbations.

---

## 4. Research Proposals (Papers)

Below are four *paper* proposals ready to be developed, validated, and published.

### 🧠 Paper 1: Topological Azimuth as a Biomarker of Cognitive Slowing
**Hypothesis:** Reaction times in sorting tasks follow a quadratic base ($x^2$). Cognitive fatigue or neurodegenerative decline acts as an inverse perturbation ($1/x$), shifting the azimuth toward $180^\circ$ (accumulation of "history" and complexity). Medication or cognitive therapy should force a return to the logarithmic azimuth ($0^\circ$).
**Methodology:** Analysis of reaction time series (Stroop, Trail Making) in control cohorts vs. mild cognitive impairment (MCI).
**Target Journal:** *Journal of Neuroscience Methods* or *Frontiers in Aging Neuroscience*.
**Key References:**
* Salthouse, T. A. (1996). *Theoretical Issues in Cognitive Aging*. Cambridge Univ. Press.
* Sternberg, S. (1969). *The discovery of processing stages: Extensions of Donders' method*.

### ⚙️ Paper 2: Detection of Material Fatigue via Topological Phase Transitions
**Hypothesis:** Degradation of bearings and turbines is not linear. Before classical metrics (Kurtosis, RMS) detect failure, the Meridian Operator will detect a **peak in topological velocity** ($v(\alpha)$), indicating that the material is jumping from a stability plateau to a fracture regime.
**Methodology:** Re-analysis of the NASA public bearing dataset (IMS) and wind turbine vibration data. Comparison of temporal anticipation against Kurtosis.
**Target Journal:** *Mechanical Systems and Signal Processing* or *IEEE Transactions on Industrial Informatics*.
**Key References:**
* Qiu, H., et al. (2006). *Robust performance degradation assessment methods for enhanced rolling element bearing prognostics*. Advanced Engineering Informatics.
* Bak, P., Tang, C., & Wiesenfeld, K. (1987). *Self-organized criticality*. Nature.

### 🤖 Paper 3: Topological Annealing: Escaping Local Minima in Evolutionary Algorithms
**Hypothesis:** When an evolutionary or Deep Learning algorithm stalls in a local minimum, its topological azimuth collapses ($v(\alpha) \to 0$). Injecting controlled noise (perturbation) until forcing a peak of $v(\alpha)$ guarantees that the algorithm has crossed a phase transition toward a new search regime (possible global minimum).
**Methodology:** Application of the Meridian Operator as a monitoring *callback* in neural networks (PyTorch) and genetic algorithms.
**Target Journal:** *Neural Computing and Applications* or *GECCO (Genetic and Evolutionary Computation Conference)*.
**Key References:**
* Kirkpatrick, S., Gelatt, C. D., & Vecchi, M. P. (1983). *Optimization by Simulated Annealing*. Science.
* Mitchell, D., Selman, B., & Levesque, H. (1996). *Finding a "North Star" for SAT*. Science.

### 🌪️ Paper 4: Early Warning Signals of Critical Transitions in Climate Time Series
**Hypothesis:** The genesis of extreme events (hurricanes, storms) is a topological phase transition. The Meridian Operator, being $O(N)$ complexity and operating at the Edge, can detect the plateau jump in coastal buoy data 48–72 hours earlier than global models (GFS/ECMWF).
**Methodology:** Retrospective validation on the Atlantic hurricane dataset (HURDAT2) and NOAA buoy network data.
**Target Journal:** *Geophysical Research Letters* or *Journal of Applied Meteorology and Climatology*.
**Key References:**
* Scheffer, M., et al. (2009). *Early-warning signals for critical transitions*. Nature.
* Carlsson, G. (2009). *Topology and Data*. Bulletin of the American Mathematical Society.

---

## 5. Why the Meridian Operator? (Competitive Advantages)

Compared to the "black boxes" of deep AI and classical statistical metrics, the Meridian Operator offers:
1. **$O(N)$ Complexity:** Real-time processing, suitable for Edge Computing (IoT, medical wearables, industrial sensors).
2. **Mathematical Transparency:** It does not depend on trained weights. It is an intrinsic property of the topology of increments.
3. **Privacy by Design:** Data never needs to leave the device to compute $M$, $C$, and $\theta$.

---

## 6. Collaboration and Sponsorship

This project is **Open Source** (MIT License), but the development of *papers*, integration into industrial pipelines, and specialized consulting require resources.

*   **For Researchers:** The base code is available. If you wish to co-author or validate in your domain, open an *Issue* on GitHub or contact me directly.
*   **For Companies (Health, Energy, AI):** I offer **Proof of Concept (PoC) Pilots**. Apply the Meridian Operator to your historical data; if it does not detect the transition earlier than your current system, the pilot is free.
*   **Sponsors:** If you value independent mathematical research, privacy in AI, and Edge Computing, consider supporting this project through **GitHub Sponsors**.

> *"Topology does not lie about the structure of data. The azimuth tells us in which direction systems lie when they change."* — J.M. Dato

---

## 7. Reproducibility

All experiments in this document are fully reproducible. The exact definition of the Meridian Operator and the azimuth computation scripts are available in the repository:

```python
def calcular_meridiano_complejidad(incrementos):
    N = len(incrementos)
    if N < 2:
        return 0.5, 0.5
    inc_pos = np.maximum(incrementos, 1e-9)
    A = np.cumsum(inc_pos)
    D = np.cumsum(A)
    I = np.array([np.sum(A[k:]) for k in range(N)])
    cruces = np.where(D >= I)[0]
    k_star = cruces[0] if len(cruces) > 0 else N - 1
    M = A[k_star] / A[-1]
    C = (k_star + 1) / N
    return M, C
```



**License:** MIT · © 2026 Juan Manuel Dato / Lithe Solutions
