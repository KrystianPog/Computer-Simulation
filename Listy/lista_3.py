# lista 3

import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats
import random


# zad 1

def zad_1(alfa, size):
    values = np.empty(size)
    hit,miss = 0,0
    while hit < size:
        x = np.random.rand()
        U = np.random.rand()
        if U <= x**alfa:
            values[hit] = x
            hit += 1
        else:
            miss += 1

    plt.title(f'Histotgram rozkładu o gęstości p(x) = {alfa+1}*x^{alfa}')
    plt.hist(values, bins=100, density=True)
    x = np.linspace(0,1,1000)
    plt.plot(x, (alfa+1)*x**alfa)
    plt.show()

    return f'Dla alfa równego {alfa} procent trafień to: {100*hit/(hit+miss)}'

#print(zad_1(5, 10**6))


# zad 2

def zad_2(size):
    values_1 = np.empty(size)
    hit_1,miss_1 = 0,0
    while hit_1 < size:
        x = np.random.uniform(0, np.pi/2)
        U = np.random.rand()
        if U <= np.sin(x):
            values_1[hit_1] = x
            hit_1 += 1
        else:
            miss_1 += 1

    plt.title('Histogram rozkładu X o gęstości p(x) = sin(x)')
    plt.hist(values_1, bins=100, density=True)
    x = np.linspace(0,np.pi/2,1000)
    plt.plot(x,np.sin(x))
    plt.show()

    C = 1/(1-np.cos(np.sqrt(np.pi/2)))
    values_2 = np.empty(size)
    hit_2,miss_2 = 0,0
    while hit_2 < size:
        x = np.random.uniform(0, (np.pi/2)**2)
        U = np.random.rand()
        if U <= C*np.sin(np.sqrt(x))/(2*np.sqrt(x)):
            values_2[hit_2] = x
            hit_2 += 1
        else:
            miss_2 += 1

    plt.title('Histogram rozkładu Y=X^2')
    plt.hist(values_2, bins=100, density=True)
    plt.show()

    values_3 = np.sqrt(values_2)

    plt.title('Histogram rozkładu X=sqrt(Y)')
    plt.hist(values_3, bins=100, density=True)
    x = np.linspace(0,np.pi/2,1000)
    plt.plot(x,np.sin(x))
    plt.show()

    return f'Procent trafień przy generowaniu X: {100*hit_1/(hit_1+miss_1)} \nProcent trafień przy generowaniu X^2: {100*hit_2/(hit_2+miss_2)}'

#print(zad_2(10**6))


# zad 3

def zad_3(lamb, size):
    C = np.sqrt(np.e)

    values_1 = np.empty(size)
    hit_1 = 0
    while hit_1 < size:
        U = np.random.rand()
        Y = np.random.exponential(1/lamb)
        if U*C*(lamb*np.exp(-lamb*Y+(Y**2)/2)) <= 1:
            values_1[hit_1] = Y
            hit_1 += 1

    plt.title('Histogram rozkładu półnormalnego |N(0,1)|')
    plt.hist(values_1, bins=100, density=True)
    plt.show()

    values_2 = np.empty(size)
    for i in range(size):
        values_2[i] = values_1[i]*random.choice([-1,1])

    plt.title('Histogram rozkładu normalnego N(0,1)')
    plt.hist(values_2, bins=100, density=True)
    x = np.linspace(-5,5,1000)
    plt.plot(x, stats.norm.pdf(x,0,1))
    plt.show()

#zad_3(1, 10**6)


# zad 4

"""def exponential(x, lamb):
    return lamb*np.exp(-lamb*x)

size = 100

x = np.linspace(0,10,size)

low = [exponential(i,1) for i in x]
high = low[1:]

y = np.linspace(0,10,10000)

plt.step(x,low)
plt.step(x,high)
plt.plot(y,exponential(y, 1))
plt.show()"""