import numpy as np
import matplotlib.pyplot as plt

RYDBERG_EV = 13.6057
HC_EV_NM = 1239.84198

Z = 1

series_list = [
    ("Lyman", 1,"magenta"),
    ("Balmer", 2,"red"),
    ("Paschen", 3,"blue"),
    ("Brackett", 4,"green"),
    ("Pfund", 5,"black"),
]

N_UPPER_LEVELS = 8

def photon_energy_eV(n_low, n_high, Z=1):
    return RYDBERG_EV * Z**2 * (1.0 / n_low**2 - 1.0 / n_high**2)

def wavelength_nm(E_eV):
    return HC_EV_NM / E_eV

data = {}
for name, n_low, color in series_list:
    n_highs = np.arange(n_low + 1, n_low + 1 + N_UPPER_LEVELS)
    energies = photon_energy_eV(n_low, n_highs, Z)
    wavelengths = wavelength_nm(energies)
    data[name] = (wavelengths, energies)

fig, ax = plt.subplots(figsize=(9, 6))

for name, n_low, color in series_list:
    wavelengths, energies = data[name]

    for lam, E in zip(wavelengths, energies):
        ax.plot([lam, lam], [0, E], linestyle="--", linewidth=0.8, color=color)

    ax.plot(wavelengths, energies, marker="*", linestyle="None",
             color=color, markersize=7, label=name)

ax.set_xlim(0, 8000)
ax.set_ylim(0, 14)
ax.set_xlabel(r"$\lambda$ /nm")
ax.set_ylabel("Photon energy /eV")
ax.set_title(f"Bohr model of Hydrogenic atom\nphoton emissions: Z = {Z}")
ax.grid(True, linestyle=":", linewidth=0.6)
ax.legend(loc="upper right", frameon=True)

plt.tight_layout()
plt.savefig("hydrogen_spectrum.png", dpi=150)
plt.show()