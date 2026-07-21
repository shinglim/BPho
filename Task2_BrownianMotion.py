import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
import Task1_randomWalk

STEP_SIZE = Task1_randomWalk.STEP_SIZE
plt.close('all')
BOX_SIZE = 100.0
N_SMALL = 50
SMALL_MASS = 1.0
SMALL_RADIUS = 0.8
LARGE_MASS = 40.0
LARGE_RADIUS = 6.0
N_FRAMES = 400

rng = np.random.default_rng(42)

def elasticCollision(x1, v1, m1, x2, v2, m2):
    delta_x = x1-x2
    dist2 = np.dot(delta_x, delta_x)
    if dist2 < 1e-12:
        return v1.copy(), v2.copy()
    delta_v = v1-v2
    common = (np.dot(delta_v, delta_x)/dist2) * delta_x
    v1_new = v1 - (2*m2/(m1+m2)) * common
    v2_new = v2 + (2*m1/(m1+m2)) * common
    return v1_new, v2_new


class BrownianSim:
    def __init__(self):
        self.box = BOX_SIZE
        self.nSmall = N_SMALL

        self.pos = rng.uniform(SMALL_RADIUS, self.box-SMALL_RADIUS, size=(self.nSmall, 2))

        self.LP_pos = np.array([self.box / 2, self.box / 2])
        self.LP_vel = np.array([0.0, 0.0])

        self.LP_trail = [self.LP_pos.copy()]

    def step(self):
        angles = rng.uniform(0.0, 2 * np.pi, self.nSmall)
        vel = STEP_SIZE*np.column_stack([np.cos(angles), np.sin(angles)])

        newPos = self.pos + vel

        for dim in range(2):
            below = newPos[:,dim] < SMALL_RADIUS
            above = newPos[:,dim] > self.box-SMALL_RADIUS
            vel[below|above,dim] *= -1
            newPos[below,dim] = SMALL_RADIUS
            newPos[above,dim] = self.box-SMALL_RADIUS

        minDist = SMALL_RADIUS + LARGE_RADIUS
        for i in range(self.nSmall):
            delta = newPos[i] - self.LP_pos
            dist = np.hypot(*delta)
            if dist < minDist:
                v1, v2 = elasticCollision(
                    self.pos[i], vel[i], SMALL_MASS,
                    self.LP_pos, self.LP_vel, LARGE_MASS,
                )
                vel[i] = v1
                self.LP_vel = v2
                newPos[i] = self.pos[i] + vel[i]
                delta2 = newPos[i] - self.LP_pos
                dist2 = np.hypot(*delta2)
                if dist2 < minDist:
                    normal = delta2 / dist2 if dist2 > 1e-9 else np.array([1.0, 0.0])
                    newPos[i] = self.LP_pos + normal * minDist

        self.pos = newPos
        self.LP_pos = self.LP_pos + self.LP_vel

        for dim in range(2):
            if self.LP_pos[dim] < LARGE_RADIUS:
                self.LP_pos[dim] = LARGE_RADIUS
                self.LP_vel[dim] *= -1
            elif self.LP_pos[dim] > self.box - LARGE_RADIUS:
                self.LP_pos[dim] = self.box - LARGE_RADIUS
                self.LP_vel[dim] *= -1

        self.LP_trail.append(self.LP_pos.copy())


def task2_brownian_motion(n_frames=N_FRAMES, out_file="brownian_motion.gif"):
    sim = BrownianSim()

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_xlim(0, sim.box)
    ax.set_ylim(0, sim.box)
    ax.set_aspect("equal")
    ax.set_facecolor("#f4f7fb")
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("Brownian motion: small particles (random walk)\n"
                 "kicking a large particle via elastic collisions")

    small_scatter = ax.scatter(sim.pos[:, 0], sim.pos[:, 1],
                                s=25, color="royalblue", zorder=5)
    trail_line, = ax.plot([], [], '-', color="orange", lw=1.2, alpha=0.8, zorder=4)
    large_circle = plt.Circle(sim.LP_pos, LARGE_RADIUS, color="firebrick", zorder=6)
    ax.add_patch(large_circle)

    def update(_frame):
        sim.step()
        small_scatter.set_offsets(sim.pos)
        large_circle.center = sim.LP_pos
        trail = np.array(sim.LP_trail)
        trail_line.set_data(trail[:, 0], trail[:, 1])
        return small_scatter, large_circle, trail_line

    global ani
    ani = FuncAnimation(fig, update, frames=n_frames, interval=30, blit=False)
    plt.show()


task2_brownian_motion()