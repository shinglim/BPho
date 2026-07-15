import random
import math
import matplotlib.pyplot as plt
import numpy as np
STEP_SIZE = 1
NUM_SMALL = 50
SMALL_MASS = 1
SMALL_RADIUS = 1

particles = []

class largeParticle:
    def __init__(self, x=500,y=500,mass=5, radius=3):
        #y,x
        self.velocity = [0,0]
        self.x = x
        self.y = y
        self.mass = mass
        self.radius = radius

LP = largeParticle()
def genSteps():
    angles = []
    #of form [y,x]
    angle = random.uniform(0, 2 * math.pi)
    angles.append(angle)
    dx = math.cos(angle)*STEP_SIZE
    dy = math.sin(angle)*STEP_SIZE

    return [dy,dx]

def genParticles():
    x = random.randint(1,1000)
    y = random.randint(1, 1000)
    return [y,x]

def near(y,x):
    if ((((y-LP.y)**2)+((x-LP.x)**2))**0.5) < (LP.radius+SMALL_RADIUS):
        return True
    else:
        return False

def getJ(smallV, largeV):
    sY,sX = smallV[0],smallV[1]
    lY,lX = largeV[0],largeV[1]
    E = 1
    Jx = ((-1*(1+E))*(sX-lX))/((1/SMALL_MASS)+(1/LP.mass))
    Jy = ((-1*(1+E))*(sY-lY))/((1/SMALL_MASS)+(1/LP.mass))
    nVx = sX + (Jx/LP.mass)
    nVy = sY + (Jy / LP.mass)

def passTime():
    for particle in particles:
        dy, dx = genSteps()
        particle[1] += dx
        particle[0] += dy
        collisionMag = 1-((((particle[0]-LP.y)**2)+((particle[1]-LP.x)**2))**0.5)
        if collisionMag>0:
            Jy,Jx = getJ([dy,dx], LP.velocity)









for i in range(NUM_SMALL):
    particles.append(genParticles())

