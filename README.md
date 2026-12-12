# Computational Physics: From Random Walks to Hydrogen Orbitals

**British Physics Olympiad Computational Challenge 2026 – Gold (team entry)**

Ten Python simulations covering classical statistical physics, early quantum theory and the full quantum-mechanical hydrogen atom. Each task turns a physical law into code, then plots or animates the result so the physics can be seen directly.

<p align="center">
  <img src="docs/images/10_orbital_3d.png" width="32%" alt="3D probability density of a hydrogen 3d orbital">
  <img src="docs/images/02_brownian_motion.gif" width="32%" alt="Animated Brownian motion simulation">
  <img src="docs/images/10_orbital_slice.png" width="32%" alt="2D slice of a hydrogen 3d orbital">
</p>

---

## What I built

This was a team entry. **I wrote all of the code**: every simulation, physics model and visualisation in this repository. <!-- OPTIONAL: add one line on what teammates did, e.g. "My teammates led the physics write-up." -->

Highlights:

- **A particle simulation with elastic collisions** (Task 2). A large particle is pushed around by 50 small ones moving randomly. The result is Brownian motion, which emerges from momentum-conserving collisions and isn't programmed in directly.
- **Hydrogen orbitals from the full wavefunction** (Task 10). The code builds ψ(n, l, m) from associated Laguerre polynomials and real spherical harmonics, then renders the probability density as a 2D slice and as a 3D isosurface.
- **Model verification, not just plotting** (Task 6). The code checks the simulated electron-diffraction rings against theory with a straight-line fit of sin θ against 1/√V.
- **Interactive tools** (Tasks 6 and 8). Sliders let you change accelerating voltage or analyser angle and watch the result update live.

---

## The tasks

| # | Topic | What it shows | Output |
|---|---|---|---|
| 1 | **Random walk** | 100 two-dimensional random walks with random step directions | <img src="docs/images/01_random_walk.png" width="220"> |
| 2 | **Brownian motion** | Random-walking small particles kick a heavy particle through elastic collisions (animated) | <img src="docs/images/02_brownian_motion.gif" width="220"> |
| 3 | **Black-body radiation and the Einstein solid** | Planck spectra at 4000–6000 K, and the Einstein heat capacity of Au, Cu and Fe approaching the Dulong–Petit limit | <img src="docs/images/03_blackbody_spectrum.png" width="220"><br><img src="docs/images/03_einstein_heat_capacity.png" width="220"> |
| 4 | **Photoelectric effect** | Stopping voltage against frequency for six metals. Every line has slope *h/e* | <img src="docs/images/04_photoelectric_effect.png" width="220"> |
| 5 | **Hydrogen emission spectrum** | Lyman to Pfund series from the Bohr model | <img src="docs/images/05_hydrogen_spectrum.png" width="220"> |
| 6 | **Electron diffraction** | Relativistic de Broglie wavelength, then Bragg rings on a phosphor screen at 1–5 kV, then a verification fit | <img src="docs/images/06_electron_diffraction_rings.png" width="220"><br><img src="docs/images/06_electron_diffraction_verification.png" width="220"> |
| 7 | **Particle in a box** | Energy levels and probability densities for an electron confined to a Bohr radius | <img src="docs/images/07_particle_in_a_box.png" width="220"> |
| 8 | **Bell's inequality** | Quantum (sin²θ) against local-hidden-variable mismatch probability, with an interactive slider | <img src="docs/images/08_bell_inequality_interactive.png" width="220"> |
| 9 | **Compton scattering** | Wavelength shift, electron recoil speed and recoil angle against scattering angle | <img src="docs/images/09_compton_scattering.png" width="220"> |
| 10 | **Hydrogenic orbitals** | Exact wavefunctions rendered in 2D and 3D | <img src="docs/images/10_orbital_slice.png" width="220"><br><img src="docs/images/10_orbital_3d.png" width="220"> |

---

## Run it

```bash
pip install -r requirements.txt
python Task10_HydrogenicOrbitals.py     # or any other task
```

Each script opens its plots in a window. Tasks 2, 6 and 8 are animated or interactive.
Python 3.10+. Task 10 needs SciPy 1.15 or newer for `sph_harm_y`.

## Tech

Python · NumPy · SciPy · Matplotlib (animation, 3D plotting and interactive widgets) · about 800 lines of code
