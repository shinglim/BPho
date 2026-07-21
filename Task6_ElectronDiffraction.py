import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

h = 6.62607015e-34
c = 2.99792458e8
m_e = 9.1093837015e-31
e_charge = 1.602176634e-19
mc2 = m_e * c**2

R_TUBE = 65.0
S_SPACINGS_NM = [0.213, 0.123]
RING_COLOURS = ["#39ff6a", "#aef58a"]
RING_LABELS = ["d = 0.213 nm (inner)", "d = 0.123 nm (outer)"]

def electron_wavelength_nm(V_volts):
    KE = e_charge * V_volts
    pc = np.sqrt(KE * (KE + 2 * mc2))
    lam_m = h * c / pc
    return lam_m * 1e9

def bragg_angle_rad(lam_nm, d_nm, n=1):
    arg = n * lam_nm / (2 * d_nm)
    arg = np.clip(arg, -1.0, 1.0)
    return np.arcsin(arg)

def ring_radius_mm(theta_rad, r=R_TUBE):
    return r * np.sin(2 * theta_rad)

def ring_radii_for_voltage(V_volts, d_list_nm=S_SPACINGS_NM, r=R_TUBE):
    lam = electron_wavelength_nm(V_volts)
    radii = []
    for d in d_list_nm:
        theta = bragg_angle_rad(lam, d)
        radii.append(ring_radius_mm(theta, r))
    return radii, lam

def render_screen(V_volts, size_mm=70, n_px=400):
    radii, lam = ring_radii_for_voltage(V_volts)
    axis = np.linspace(-size_mm, size_mm, n_px)
    X, Y = np.meshgrid(axis, axis)
    rho = np.sqrt(X**2 + Y**2)
    img = 1.4 * np.exp(-(rho / 3.0) ** 2)
    img += 0.15 * np.exp(-(rho / 40.0) ** 2)

    ring_width = 1.1
    for x_ring in radii:
        img += 0.9 * np.exp(-((rho - x_ring) ** 2) / (2 * ring_width ** 2))

    img = img / img.max()
    return img, radii, lam

def plot_gallery(V_list_kV=(1, 2, 3, 4, 5)):
    fig, axes = plt.subplots(1, len(V_list_kV), figsize=(3 * len(V_list_kV), 3.4),
                              facecolor="black")
    for ax, V_kV in zip(axes, V_list_kV):
        img, radii, lam = render_screen(V_kV * 1000)
        ax.imshow(img, cmap="Greens_r" if False else _phosphor_cmap(),
                  extent=[-70, 70, -70, 70], vmin=0, vmax=1)
        ax.set_title(f"V = {V_kV} kV\n\u03bb = {lam*1000:.1f} pm", color="white", fontsize=10)
        ax.set_xticks([]); ax.set_yticks([])
        ax.set_facecolor("black")
    fig.suptitle("Simulated electron-diffraction rings vs accelerating voltage",
                 color="white", fontsize=13)
    fig.patch.set_facecolor("black")
    plt.tight_layout()
    plt.savefig("electron_diffraction_gallery.png", dpi=150, facecolor="black")
    return fig


def _phosphor_cmap():
    from matplotlib.colors import LinearSegmentedColormap
    return LinearSegmentedColormap.from_list("phosphor", ["black", "#0a3d0a", "#39ff6a", "#e8ffe0"])


def interactive_demo():
    fig, ax = plt.subplots(figsize=(6, 6.5), facecolor="black")
    plt.subplots_adjust(bottom=0.18)

    V0_kV = 3.0
    img, radii, lam = render_screen(V0_kV * 1000)
    im = ax.imshow(img, cmap=_phosphor_cmap(), extent=[-70, 70, -70, 70],
                    vmin=0, vmax=1)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_facecolor("black")
    title = ax.set_title(f"V = {V0_kV:.1f} kV   \u03bb = {lam*1000:.2f} pm   "
                          f"rings: {radii[0]:.1f} mm, {radii[1]:.1f} mm",
                          color="white", fontsize=10)

    ax_slider = plt.axes([0.2, 0.06, 0.6, 0.04], facecolor="#333333")
    slider = Slider(ax_slider, "V (kV)", 1.0, 5.0, valinit=V0_kV, color="#39ff6a")

    def update(val):
        V_kV = slider.val
        img, radii, lam = render_screen(V_kV * 1000)
        im.set_data(img)
        title.set_text(f"V = {V_kV:.1f} kV   \u03bb = {lam*1000:.2f} pm   "
                        f"rings: {radii[0]:.1f} mm, {radii[1]:.1f} mm")
        fig.canvas.draw_idle()

    slider.on_changed(update)
    fig.patch.set_facecolor("black")
    plt.show()
    return fig, slider

def plot_verification(V_kV_range=np.linspace(1, 5, 25)):
    V_volts = V_kV_range * 1000.0
    inv_sqrtV = 1.0 / np.sqrt(V_volts)

    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    fits = {}

    for d_nm, color, label in zip(S_SPACINGS_NM, ["tab:blue", "tab:red"], RING_LABELS):
        sin_half_phi = np.empty_like(V_volts)
        for i, V in enumerate(V_volts):
            radii, lam = ring_radii_for_voltage(V, d_list_nm=[d_nm])
            x = radii[0]
            theta_meas = 0.5 * np.arcsin(np.clip(x / R_TUBE, -1, 1))
            sin_half_phi[i] = np.sin(theta_meas)

        ax.plot(inv_sqrtV, sin_half_phi, "o", color=color, markersize=4, label=label)

        slope = np.sum(inv_sqrtV * sin_half_phi) / np.sum(inv_sqrtV ** 2)
        fit_line = slope * inv_sqrtV
        ax.plot(inv_sqrtV, fit_line, "-", color=color, linewidth=1,
                 label=f"fit: slope = {slope:.4e}")
        fits[d_nm] = slope

    ax.set_xlabel(r"$1/\sqrt{V}$   (V in volts)")
    ax.set_ylabel(r"$\sin(\phi/2) = \sin\theta_{Bragg}$")
    ax.set_title("Verification: straight-line check of the diffraction model")
    ax.legend(fontsize=8)
    ax.grid(True, linestyle=":", linewidth=0.6)
    plt.tight_layout()
    plt.savefig("electron_diffraction_verification.png", dpi=150)
    return fig, fits

if __name__ == "__main__":
    plot_gallery()
    fig2, fits = plot_verification()
    print("Fitted slopes sin(phi/2) = slope * (1/sqrt(V)):")
    for d, s in fits.items():
        print(f"  d = {d} nm  ->  slope = {s:.6e}  (V in volts)")