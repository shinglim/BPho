import random
import math
import matplotlib.pyplot as plt
import numpy as np
NUM_TRIALS = 100
NUM_STEPS = 100
STEP_SIZE = 1
stepQueue = []

def genSteps():
    angles = []
    #of form [y,x]
    coordChanges = []
    for i in range(NUM_STEPS):
        angle = random.uniform(0, 2 * math.pi)
        angles.append(angle)
        dx = math.cos(angle)*STEP_SIZE
        dy = math.sin(angle)*STEP_SIZE
        coordChanges.append([dy,dx])

    return coordChanges


def main():
    for trial in range(NUM_TRIALS):
        stepQueue.append(genSteps())

    fig, ax = plt.subplots(figsize=(8, 8))
    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    cmap = plt.cm.hsv
    colours = cmap(np.linspace(0, 1, NUM_TRIALS, endpoint=False))

    for i in range(len(stepQueue)):
        sx = [0]
        sy = [0]
        for dy, dx in stepQueue[i]:
            sx.append(sx[-1] + dx)
            sy.append(sy[-1] + dy)

        ax.plot(sx, sy, color=colours[i], lw=0.5, alpha=0.75)

    ax.set_title(f'Random walk: {NUM_TRIALS} Trials, {NUM_STEPS} Steps, Step size = {STEP_SIZE}',
                 fontsize=11)
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.25, linewidth=0.5)
    plt.show()

if __name__ == "__main__":
    main()




