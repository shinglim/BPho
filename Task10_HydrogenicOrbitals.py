import numpy as np
from scipy.special import genlaguerre, sph_harm_y, factorial
import matplotlib.pyplot as plt

A0 = 0.529177210903
RY_EV = 13.605693122994

def radial_R(n, l, Z, r_ang):
    a = A0 / Z
    rho = 2.0 * r_ang / (n * a)
    norm = np.sqrt((2.0 / (n * a)) ** 3 * factorial(n - l - 1)
                   / (2.0 * n * factorial(n + l)))
    lag = genlaguerre(n - l - 1, 2 * l + 1)(rho)
    return norm * np.exp(-rho / 2.0) * rho ** l * lag


def real_spherical_harmonic(l, m, theta, phi):
    if m == 0:
        return sph_harm_y(l, 0, theta, phi).real
    elif m > 0:
        return np.sqrt(2.0) * (-1) ** m * sph_harm_y(l, m, theta, phi).real
    else:
        return np.sqrt(2.0) * (-1) ** m * sph_harm_y(l, -m, theta, phi).imag

def psi_nlm(n, l, m, Z, r_ang, theta, phi):
    R = radial_R(n, l, Z, r_ang)
    Y = real_spherical_harmonic(l, m, theta, phi)
    return R * Y

def prob_density(n, l, m, Z, r_ang, theta, phi):
    psi = psi_nlm(n, l, m, Z, r_ang, theta, phi)
    return psi ** 2

def energy_eV(n, Z):
    return -RY_EV * Z ** 2 / n ** 2


def orbital_extent_ang(n, Z):
    return 1.5 * n ** 2 * (A0 / Z)

def plot_2d_slice(n, l, m, Z, grid_n=400):
    half = orbital_extent_ang(n, Z)
    x = np.linspace(-half, half, grid_n)
    y = np.linspace(-half, half, grid_n)
    X, Y = np.meshgrid(x, y)

    r = np.sqrt(X ** 2 + Y ** 2)
    theta = np.full_like(r, np.pi / 2.0)          # z = 0  ->  polar angle = 90 deg
    phi = np.arctan2(Y, X)

    dens = prob_density(n, l, m, Z, r, theta, phi)
    dens_norm = dens / dens.max()

    fig, ax = plt.subplots(figsize=(5.6, 5.2))
    im = ax.pcolormesh(x, y, dens_norm, cmap="jet", shading="auto",
                        vmin=0, vmax=1)
    ax.set_aspect("equal")
    ax.set_xlabel("x /Angstroms")
    ax.set_ylabel("y /Angstroms")
    ax.set_title(f"z=0 plane   Z={Z}   n={n}   L={l}   M={m}")
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cb.set_label(r"$|\psi|^2$  (normalized)")
    fig.tight_layout()
    return fig


# ----------------------------------------------------------------------
# 3D isosurface of |psi|^2
# ----------------------------------------------------------------------
def plot_3d_isosurface(n, l, m, Z, grid_n=120,
                       iso_frac=0.15):

    half = orbital_extent_ang(n, Z)

    lin = np.linspace(-half, half, grid_n)
    X, Y, Zc = np.meshgrid(lin, lin, lin, indexing="ij")

    r = np.sqrt(X**2 + Y**2 + Zc**2)
    r_safe = np.where(r == 0, 1e-12, r)

    theta = np.arccos(np.clip(Zc/r_safe, -1, 1))
    phi = np.arctan2(Y, X)

    dens = prob_density(n, l, m, Z, r, theta, phi)
    dens /= dens.max()
    mask = dens > iso_frac

    xs = X[mask]
    ys = Y[mask]
    zs = Zc[mask]
    vals = dens[mask]

    fig = plt.figure(figsize=(6.5,6))
    ax = fig.add_subplot(111, projection='3d')

    p = ax.scatter(
        xs,
        ys,
        zs,
        c=vals,
        cmap='jet',
        s=3,
        marker='o',
        linewidth=0,
        alpha=0.9
    )

    lim = np.max(np.abs([xs,ys,zs]))*1.05

    ax.set_xlim(-lim,lim)
    ax.set_ylim(-lim,lim)
    ax.set_zlim(-lim,lim)

    ax.set_box_aspect([1,1,1])

    ax.set_xlabel("x in Angstroms")
    ax.set_ylabel("y in Angstroms")
    ax.set_zlabel("z in Angstroms")

    E = energy_eV(n,Z)

    ax.set_title(
        f"Z={Z}, A={Z}, orbital 3D E={E:.4f}eV\nM={m}",
        fontsize=16
    )

    cb = fig.colorbar(p, ax=ax, pad=0.08)
    cb.set_label(r"$|\psi|^2$")

    plt.tight_layout()
    return fig




plot_2d_slice(n=3, l=2, m=-2, Z=1)

plot_3d_isosurface(n=3,l=2,m=0,Z=1,grid_n=130,iso_frac=0.17)

plt.show()