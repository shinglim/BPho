import numpy as np
import matplotlib.pyplot as plt

h = 6.62607015e-34
hbar = h / (2*np.pi)
eV = 1.602176634e-19

m = 9.1094e-31
L = 0.5292e-10

def energy(n, m=m, L=L):
    return (n**2 * h**2) / (8 * m * L**2)

def psi(n, x, L=L):
    return np.sqrt(2.0/L) * np.sin(n * np.pi * x / L)

n_values = np.arange(1, 7)
E_J = energy(n_values)
E_eV = E_J / eV

fig1, ax1 = plt.subplots(figsize=(6, 5))
ax1.plot(n_values, E_eV, 'o-', color='darkorange', markersize=8, linewidth=1.5)
for n, E in zip(n_values, E_eV):
    ax1.annotate(f"{E:.1f} eV", (n, E), textcoords="offset points",
                 xytext=(6, 4), fontsize=9)
ax1.set_xlabel("Quantum number, n")
ax1.set_ylabel("Energy, E$_n$ / eV")
ax1.set_title(f"Particle in a box: Energy vs n\nm = {m:.4e} kg,  L = {L*1e10:.4f} \u00c5")
ax1.set_xticks(n_values)
ax1.grid(alpha=0.4, linestyle=':')
fig1.tight_layout()
plt.show()

x = np.linspace(0, L, 2000)
x_ang = x * 1e10

fig2, ax2 = plt.subplots(figsize=(7, 5.5))
colors = ['tab:blue', 'tab:green', 'tab:red']
for n, c in zip([1, 2, 3], colors):
    prob_density = psi(n, x)**2
    En_eV = energy(n) / eV
    ax2.plot(x_ang, prob_density / 1e10, color=c,
             label=f"n = {n}  E = {En_eV:.4f}eV")

ax2.set_xlabel("x / angstroms")
ax2.set_ylabel(r"Probability density  ($\times 10^{10}$ m$^{-1}$)")
ax2.set_title(f"Particle in a box\nm = {m:.4e}kg")
ax2.set_xlim(0, L*1e10)
ax2.set_ylim(0, None)
ax2.grid(alpha=0.4, linestyle=':')
ax2.legend(loc='upper right', frameon=True)
fig2.tight_layout()
plt.show()