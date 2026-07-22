import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider


# ---------------------------------------------------------------------
# 1. Physics: the two mismatch-probability models
# ---------------------------------------------------------------------
def quantum_mismatch(theta_rad):
    """Quantum mechanical mismatch probability for angle difference theta (radians)."""
    return np.sin(theta_rad) ** 2


def classical_mismatch(theta_rad):
    """Local-hidden-variable ('classical') mismatch probability, linear in theta.
    Defined on theta in [0, pi/2]; clipped outside that range."""
    theta_rad = np.clip(theta_rad, 0, np.pi / 2)
    return (2 / np.pi) * theta_rad


# ---------------------------------------------------------------------
# 2. Static comparison plot
# ---------------------------------------------------------------------
def plot_comparison():
    theta_deg = np.linspace(0, 90, 400)
    theta_rad = np.deg2rad(theta_deg)

    p_q = quantum_mismatch(theta_rad)
    p_c = classical_mismatch(theta_rad)

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(theta_deg, p_q, label="Quantum: sin²(θ)", color="crimson", lw=2)
    ax.plot(theta_deg, p_c, label="Classical: 2θ/π", color="steelblue", lw=2, ls="--")
    ax.fill_between(theta_deg, p_q, p_c, color="grey", alpha=0.15,
                     label="Bell-inequality gap")

    ax.set_xlabel("Angle between analyzers, θ (degrees)")
    ax.set_ylabel("Mismatch probability")
    ax.set_title("Classical vs Quantum Mismatch Probability")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


# ---------------------------------------------------------------------
# 3. Interactive calculator (slider)
# ---------------------------------------------------------------------
def interactive_calculator():
    theta_deg = np.linspace(0, 90, 400)
    theta_rad = np.deg2rad(theta_deg)
    p_q_curve = quantum_mismatch(theta_rad)
    p_c_curve = classical_mismatch(theta_rad)

    fig, (ax_curve, ax_bar) = plt.subplots(1, 2, figsize=(11, 5))
    plt.subplots_adjust(bottom=0.25)

    # left: full curves + moving marker
    ax_curve.plot(theta_deg, p_q_curve, color="crimson", lw=2, label="Quantum")
    ax_curve.plot(theta_deg, p_c_curve, color="steelblue", lw=2, ls="--", label="Classical")
    marker_q, = ax_curve.plot([], [], "o", color="crimson", ms=10)
    marker_c, = ax_curve.plot([], [], "o", color="steelblue", ms=10)
    ax_curve.set_xlabel("θ (degrees)")
    ax_curve.set_ylabel("Mismatch probability")
    ax_curve.legend()
    ax_curve.grid(alpha=0.3)

    # right: bar chart at the chosen angle
    bars = ax_bar.bar(["Classical", "Quantum"], [0, 0],
                       color=["steelblue", "crimson"])
    ax_bar.set_ylim(0, 1)
    ax_bar.set_ylabel("Mismatch probability")

    # slider
    ax_slider = plt.axes([0.25, 0.08, 0.5, 0.04])
    slider = Slider(ax_slider, "θ (deg)", 0, 90, valinit=30)

    def update(val):
        theta = slider.val
        th_rad = np.deg2rad(theta)
        pq = quantum_mismatch(th_rad)
        pc = classical_mismatch(th_rad)

        marker_q.set_data([theta], [pq])
        marker_c.set_data([theta], [pc])

        bars[0].set_height(pc)
        bars[1].set_height(pq)
        ax_bar.set_title(f"θ = {theta:.1f}°   |   P_q = {pq:.3f}   P_c = {pc:.3f}")

        fig.canvas.draw_idle()

    slider.on_changed(update)
    update(30)  # initialize
    return fig, slider


if __name__ == "__main__":
    plot_comparison()
    fig, slider = interactive_calculator()  # keep `slider` referenced so it stays alive
    plt.show()
