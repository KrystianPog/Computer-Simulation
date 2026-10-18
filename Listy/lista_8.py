# lista 8

import numpy as np
import matplotlib.pyplot as plt


# zad 1

def discrete_markow(x: int, P: np.matrix, size: int):
    rng = np.random.default_rng()
    vals = np.array(x)
    rows = P.A

    while np.size(vals) < size:
        prob = rows[x-1]
        x = rng.choice(np.arange(1,len(P)+1), p=prob)
        vals = np.append(vals, x)

    return vals

def show_discrete_markow(x: int, P: np.matrix, size: int):
    vals = discrete_markow(x,P,size)
    x = np.arange(1,len(P)+2)

    print(np.linalg.eig(P.T)[1])

    plt.hist(vals, bins=x, align='left', density=True)
    plt.show()


A = np.matrix([[0, 1/2, 1/2],[1/2, 1/2, 0],[1/2, 1/2, 0]])
show_discrete_markow(1,A,10**4)


# zad 2

def continuous_markow(x: int, P: np.matrix, lamb: np.ndarray, size: int):
    rng = np.random.default_rng()
    vals = np.array(x)
    rows = P.A

    while np.size(vals) < size:
        prob = rows[x-1]
        x = rng.choice(np.arange(1,len(P)+1), p=prob)
        vals = np.append(vals, x)

    times = np.empty(size, dtype=float)
    t = 0
    for i,val in enumerate(vals):
        t += rng.exponential(1/lamb[val-1])
        times[i] = t

    return np.array([vals,times])


def show_continuous_markow(x: int, P: np.matrix, lamb: np.ndarray, size: int):
    vals, times = continuous_markow(x, P, lamb, size)

    plt.hlines(vals[:-1], xmin=times[1:], xmax=times[:-1])
    plt.scatter(times, vals, zorder=3)
    plt.scatter(times[1:], vals[:-1], color='white', edgecolor='C0', zorder=2)
    plt.show()


B = np.matrix([[0, 1/2, 1/2],[1/2, 0, 1/2],[1/2, 1/2, 0]])
lamb = np.array([1/2, 1, 2])

show_continuous_markow(1,B,lamb, 10)