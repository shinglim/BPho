# BPhO Computational Challenge 2026

My code for the British Physics Olympiad Computational Challenge 2026. We entered as a team and got a Gold award. I wrote all of the code.

There are ten tasks, going from random walks up to hydrogen atom orbitals. Each one is a Python script that models a bit of physics and plots the result.

<p align="center">
  <img src="docs/images/10_orbital_3d.png" width="32%" alt="3D plot of a hydrogen 3d orbital">
  <img src="docs/images/02_brownian_motion.gif" width="32%" alt="Brownian motion animation">
  <img src="docs/images/10_orbital_slice.png" width="32%" alt="2D slice of a hydrogen 3d orbital">
</p>

## Tasks

| # | Topic | Description | Output |
|---|---|---|---|
| 1 | Random walk | 100 random walks in 2D, each step in a random direction | <img src="docs/images/01_random_walk.png" width="220"> |
| 2 | Brownian motion | Small particles move randomly and collide elastically with one large particle, which drifts around as a result. Animated. | <img src="docs/images/02_brownian_motion.gif" width="220"> |
| 3 | Black-body radiation and heat capacity | Planck spectra at 4000, 5000 and 6000 K. Einstein model heat capacity for gold, copper and iron, which levels off at the Dulong–Petit limit. | <img src="docs/images/03_blackbody_spectrum.png" width="220"><br><img src="docs/images/03_einstein_heat_capacity.png" width="220"> |
| 4 | Photoelectric effect | Stopping voltage against frequency for six metals. All the lines have gradient h/e. | <img src="docs/images/04_photoelectric_effect.png" width="220"> |
| 5 | Hydrogen spectrum | Emission lines for the Lyman to Pfund series using the Bohr model | <img src="docs/images/05_hydrogen_spectrum.png" width="220"> |
| 6 | Electron diffraction | Works out the electron wavelength (with the relativistic correction) and draws the diffraction rings for 1–5 kV. There is a slider to change the voltage, and a straight-line fit to check the results. | <img src="docs/images/06_electron_diffraction_rings.png" width="220"><br><img src="docs/images/06_electron_diffraction_verification.png" width="220"> |
| 7 | Particle in a box | Energy levels and wavefunctions for an electron in a box the size of a Bohr radius | <img src="docs/images/07_particle_in_a_box.png" width="220"> |
| 8 | Bell's inequality | Compares the quantum prediction (sin²θ) with a classical hidden-variable model. Has a slider for the angle. | <img src="docs/images/08_bell_inequality_interactive.png" width="220"> |
| 9 | Compton scattering | Wavelength shift, electron recoil speed and recoil angle against scattering angle | <img src="docs/images/09_compton_scattering.png" width="220"> |
| 10 | Hydrogen orbitals | Builds the wavefunction from Laguerre polynomials and spherical harmonics, then plots the probability density as a 2D slice and in 3D | <img src="docs/images/10_orbital_slice.png" width="220"><br><img src="docs/images/10_orbital_3d.png" width="220"> |

## Running the code

```bash
pip install -r requirements.txt
python Task10_HydrogenicOrbitals.py
```

Swap in any other task file. The plots open in a window. Task 10 needs SciPy 1.15 or newer.

Built with Python, NumPy, SciPy and Matplotlib.

