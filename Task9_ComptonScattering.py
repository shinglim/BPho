import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------
# Physical constants (SI units)
# ---------------------------------------------------------------------
h = 6.62607015e-34      # Planck constant, J s
c = 2.99792458e8        # speed of light, m/s
m_e = 9.1093837015e-31  # electron rest mass, kg
m_e_c2 = m_e * c**2     # electron rest energy, J

# ---------------------------------------------------------------------
# INPUT: incident photon wavelength - change this to your problem's value
# ---------------------------------------------------------------------
lambda0_m = 0.0711e-9    # metres (0.0711 nm)

# ---------------------------------------------------------------------
# theta sweep
# ---------------------------------------------------------------------
theta_deg = np.linspace(0.01, 180, 500)   # avoid exactly 0 for cot() safety
theta_rad = np.deg2rad(theta_deg)

# ---------------------------------------------------------------------
# Compton shift and fractional shift
# ---------------------------------------------------------------------
compton_wavelength = h / (m_e * c)                       # h / m_e c
delta_lambda = compton_wavelength * (1 - np.cos(theta_rad))
fractional_shift = delta_lambda / lambda0_m

# ---------------------------------------------------------------------
# Photon / electron energies
# ---------------------------------------------------------------------
E0 = h * c / lambda0_m
alpha = E0 / m_e_c2
E1 = E0 / (1 + alpha * (1 - np.cos(theta_rad)))
T = E0 - E1  # electron kinetic energy

# ---------------------------------------------------------------------
# Electron recoil speed (relativistic)
# ---------------------------------------------------------------------
gamma = 1 + T / m_e_c2
v = c * np.sqrt(1 - 1 / gamma**2)

# ---------------------------------------------------------------------
# Electron recoil angle phi
#   cot(phi) = (1 + alpha) * tan(theta/2)
#   => phi = arctan( 1 / [(1+alpha) * tan(theta/2)] )
# ---------------------------------------------------------------------
tan_half_theta = np.tan(theta_rad / 2)
# guard against division by zero at theta -> 0
with np.errstate(divide="ignore"):
    cot_phi = (1 + alpha) * tan_half_theta
    phi_rad = np.arctan(1 / cot_phi)
phi_deg = np.rad2deg(phi_rad)

# ---------------------------------------------------------------------
# Plots
# ---------------------------------------------------------------------
fig, axes = plt.subplots(3, 1, figsize=(7, 11), sharex=True)

axes[0].plot(theta_deg, fractional_shift, color="darkorange", lw=2)
axes[0].set_ylabel(r"Wavelength shift $\Delta\lambda / \lambda$")
axes[0].set_title("Compton Scattering vs Photon Scattering Angle")
axes[0].grid(alpha=0.3)

axes[1].plot(theta_deg, v / 1e6, color="seagreen", lw=2)
axes[1].set_ylabel("Electron recoil speed v (×10⁶ m/s)")
axes[1].grid(alpha=0.3)

axes[2].plot(theta_deg, phi_deg, color="royalblue", lw=2)
axes[2].set_ylabel("Electron recoil angle φ (degrees)")
axes[2].set_xlabel("Photon scattering angle θ (degrees)")
axes[2].grid(alpha=0.3)

fig.tight_layout()
plt.show()
