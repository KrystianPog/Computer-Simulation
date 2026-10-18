# lista 4

import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats
import random


# zad 1

def cauchy(size, mi, gamma):
    Z = np.empty(size)
    hit = 0
    while hit < size:
        X = random.random()
        Y = np.random.uniform(-1,1)
        if X**2+Y**2 <= 1:
            Z[hit] = (Y*gamma)/X + mi
            hit += 1

    plt.hist(Z, bins=np.arange(-10*gamma+mi, 10*gamma+mi, 0.1), density=True)

    z = np.linspace(-10*gamma+mi, 10*gamma+mi, size)
    f = stats.cauchy(mi,gamma).pdf(z)
    plt.plot(z,f)
    plt.show()

cauchy(10**6, 4, 5)


# zad 2

def normal(size, mi, sigma):
    Z = np.empty(size)
    hit = 0
    while hit < size:
        X = np.random.uniform(0,1)
        Y = np.random.uniform(-1,1)
        if Y**2 <= -4*X**2*np.log(X):
            Z[hit] = (Y*sigma)/X + mi
            hit += 1

    plt.hist(Z, bins=np.arange(-3.5*sigma+mi, 3.5*sigma+mi, 0.1), density=True)

    z = np.linspace(-3.5*sigma+mi, 3.5*sigma+mi, size)
    f = stats.norm(mi,sigma).pdf(z)
    plt.plot(z,f)
    plt.show()

normal(10**6, 1, 2)