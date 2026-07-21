import numpy as np
import matplotlib.pyplot as plt
h = 6.62607015e-34
c = 2.99792458e8
kB = 1.380649e-23
R = 8.314462618

def planck(wavelength_m, T):
    a = 2.0 * h * c**2
    x = (h * c) / (wavelength_m * kB * T)
    return a / (wavelength_m**5 * (np.exp(x) - 1.0))

wavelengthsNM = np.linspace(100, 2500, 2000)
wavelengthsNM = wavelengthsNM * 1e-9
temperatures = [4000, 5000, 6000]
colors = {4000: "blue", 5000: "red", 6000: "gold"}
fig1, ax1 = plt.subplots(figsize=(8, 6))

for T in temperatures:
    B = planck(wavelengthsNM, T)
    BPerNM = B * 1e-9
    ax1.plot(wavelengthsNM, BPerNM, color=colors[T], label=f"T = {T} K")

ax1.set_ylim(bottom=0)
ax1.set_title("Solar Irradiance vs Wavelength")
ax1.set_xlabel("Wavelength / nm")
ax1.set_ylabel(r"Irradiance / W m$^{-2}$/nm")
ax1.legend()
ax1.grid(alpha=0.3)
plt.show()



def einsteinHeatCapacity(T, theta_E):
    x = theta_E / T
    with np.errstate(over="ignore", invalid="ignore"):
        Cv = 3.0 * R * x**2 * np.exp(x) / (np.exp(x) - 1.0)**2
    return Cv

solids = {"Gold (Au)": 170.0, "Copper (Cu)": 344.0, "Iron (Fe)": 470.0}
TRange = np.linspace(1, 800, 2000)
fig2, ax2 = plt.subplots(figsize=(8, 6))

for name, thetaE in solids.items():
    Cv = einsteinHeatCapacity(TRange, thetaE)
    ax2.plot(TRange, Cv, label=f"{name}  ($\\theta_E$ = {thetaE:.0f} K)")

ax2.axhline(3 * R, color="gray", linestyle="--", linewidth=1, label="Dulong-Petit limit (3R)")
ax2.set_ylim(bottom=0)
ax2.set_title("Einstein Model: Molar Heat Capacity vs Temperature")
ax2.set_xlabel("Temperature / K")
ax2.set_ylabel(r"$C_V$ / J mol$^{-1}$ K$^{-1}$")
ax2.legend()
ax2.grid(alpha=0.3)
plt.show()