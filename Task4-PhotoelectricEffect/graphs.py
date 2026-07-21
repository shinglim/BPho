import numpy as np
import matplotlib.pyplot as plt

h = 6.62607015e-34
c = 2.99792458e8
e = 1.602176634e-19

h_eV_s = h / e

WORK_FUNCTIONS_eV = {
    "Caesium":2.10,
    "Sodium":2.28,
    "Potassium":2.30,
    "Zinc":4.33,
    "Copper":4.70,
    "Platinum":6.35,
}


def threshold_frequency(phi_eV):
    return phi_eV / h_eV_s


def threshold_wavelength(phi_eV):
    return (h_eV_s * c) / phi_eV


def stopping_voltage_vs_freq(f, phi_eV):
    f = np.asarray(f, dtype=float)
    V = h_eV_s * f - phi_eV
    return np.clip(V, 0.0, None)


def stopping_voltage_vs_wavelength(wavelength_m, phi_eV):
    wavelength_m = np.asarray(wavelength_m, dtype=float)
    f = c / wavelength_m
    return stopping_voltage_vs_freq(f, phi_eV)

colors = plt.cm.tab10(np.linspace(0, 1, len(WORK_FUNCTIONS_eV)))
fig, ax = plt.subplots(figsize=(8, 6))
F_MAX = 2.2e15
f = np.linspace(0, F_MAX, 2000)

for (name, phi), col in zip(WORK_FUNCTIONS_eV.items(), colors):
    V = stopping_voltage_vs_freq(f, phi)
    ax.plot(f / 1e15, V, color=col, lw=2, label=f"{name},  $\\phi$={phi:.2f} eV")
    f0 = threshold_frequency(phi)
    ax.plot(f0 / 1e15, 0, 'o', color=col, ms=5)

ax.axhline(0, color='k', lw=0.8)
ax.set_xlabel("Frequency, f  (×10$^{15}$ Hz)")
ax.set_ylabel("Stopping voltage, $V_{stop}$  (V)")
ax.set_title("Photoelectric effect: stopping voltage vs frequency\n"
             r"$eV_{stop} = hf - \phi$   (slope of every line = $h/e$)")
ax.legend(loc="upper left", fontsize=9)
ax.set_xlim(0, F_MAX / 1e15)
ax.set_ylim(bottom=0)
ax.grid(alpha=0.3)
plt.show()

