import numpy as np
from scipy import constants
import matplotlib.pyplot as plt
#Plancks constant
h = constants.h
#speed of light
c = constants.c
#boltzmann constant
k = constants.k

def blackBodySpectrum():
    temps = [3000, 4000, 5000, 6000]
    colours = ['#FF3800', '#FF8000', '#FFCC00', '#AAD4FF']
    def getSpectralRadiance(wavelength, temperature):
        p1 = (2*h*(c**2))/(wavelength**5)
        p2 = 1/((np.exp((h*c)/(wavelength*k*temperature)))-1)
        return p1* p2

    def genWavelengths(start, stop, dif):
        wavelengths = []
        for i in range(start, stop, dif):
            wavelengths.append(i*(1*(10**-9)))
        return wavelengths

    waveLengths = genWavelengths(100, 2500, 10)
    fig, ax = plt.subplots(figsize=(8, 8))
    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    for i in range(len(temps)):
        B = []
        for waveLength in waveLengths:
            B.append(getSpectralRadiance(waveLength, temps[i]))
        ax.plot(waveLengths, B, color=colours[i], label=f'T = {temps[i]} K')

    ax.set_title('Solar Irradiance vs Wavelength',fontsize=11)
    ax.set_xlabel('Wavelength /nm')
    ax.set_ylabel(r'Irradiance /Wm$^{-2}$/nm')
    ax.grid(True, alpha=0.25, linewidth=0.5)
    ax.legend()

    plt.tight_layout()
    plt.show()

def molarHeatCapVtemp():
    None
