# Quantum Trigger and Calorimetric Balance — Pre-Breakdown Simulation

This component implements the analytical and computational modeling of the **Scale 1 sub-nanosecond Fowler-Nordheim quantum trigger** and its associated **calorimetric energy balance** under ultra-high vacuum (UHV) conditions. It evaluates pre-breakdown current stability and confined thermal energy accumulation at a nano-metric cathode apex prior to plasma ignition.

## 📊 Visual Output

The script renders a dual-axis temporal evolution plot spanning from $0$ to $1.5\ \text{ns}$:

* **Pre-Breakdown Fowler-Nordheim Current $\(I_{\text{FN}}(t)\)$:** Tracks the constant quantum field emission current ($62.83\ \text{mA}$) sustained across the effective hemispherical apex area ($A_{\text{eff}} = 6.2832 \times 10^{-14}\ \text{m}^2$) up to the $1.0\ \text{ns}$ cutoff.
* **Confined Thermal Energy $\(E_{\text{inj}}(t)\)$:** Maps the linear accumulation of injected thermal energy driven by an instantaneous power of $P = 3,141.59\ \text{W}$ at $V_0 = 50\ \text{kV}$, pinpointing the **Thermal Micro-Eruption** threshold ($E_{\text{inj}} = 3.1415\ \mu\text{J}$) at $t = 1.0\ \text{ns}$.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Computes effective emission area via $A_{\text{eff}} = 2\pi r_{\text{tip}}^2$ ($r_{\text{tip}} = 0.1\ \mu\text{m}$), enforces the adopted thermal stability current density limit ($J_{\text{lim}} = 10^{12}\ \text{A/m}^2$), and integrates instantaneous power $P = V_0 \cdot I_{\text{FN}}$ over the $1.0\ \text{ns}$ trigger window.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Generates a 300 DPI dual-axis (`twinx`) analytical figure and prints exact console diagnostics for trigger current and total injected energy.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```
2. Run the computational script:
   ```bash
   python quantum_trigger_calorimetric_balance.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
