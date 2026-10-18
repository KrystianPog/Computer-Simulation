# lista 6

import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats


def Poisson_point_process(T, lamb):
    rng = np.random.default_rng()
    t = [0]
    s = 0

    while t[-1] < T:
        s += rng.exponential(1/lamb)
        t.append(s)

    return np.array(t[1:-1])


def show_Poisson(T, lamb):
    t = np.array([0] + Poisson_point_process(T,lamb) + [T])
    N = np.array([0] + [i for i in range(len(t)-1)])

    plt.hlines(N[1:], xmin=t[1:], xmax=t[:-1])
    plt.scatter(t,N, color='white', edgecolor='C0', zorder=2)
    plt.scatter(t[:-1],N[1:], zorder=3)

    ti = [f't{i}' for i in range(len(t)-1)]
    ti.append('T')

    plt.title(f'Proces Poissona dla T = {T}', fontweight='bold')
    plt.yticks(N,N)
    plt.xticks(t,ti)
    plt.show()

#show_Poisson(10,1)


def N_t(T, lamb, size):
    N = np.empty(size, dtype=int)
    for i in range(size):
        N[i] = len(Poisson_point_process(T,lamb))

    return N


def show_N(T, lamb, size):
    N = N_t(T, lamb, size)

    x = np.arange(0,max(N)+1)
    f = stats.poisson.pmf(x,T*lamb)

    plt.hist(N, density=True, bins=x, rwidth=0.3, align='left', label=r'histogram częstości dla $N_t$')
    plt.plot(x, f, label='funkcja rozkładu prawdopodobieństwa')
    plt.xticks(x)

    plt.title(r'Porównanie histogrmu częstości $N_t$' + '\n' + r'z funkją rozkładu prawdopodobieństwa dla $X \textasciitilde Pois(\lambda \cdot T)$')
    plt.legend()
    plt.show()

#show_N(10, 1, 10**6)


def test_N(T, lamb, size):
    N_1 = N_t(T, lamb, size)

    biggest = max(N_1)

    x_1 = np.arange(0, biggest + T*lamb + 1)
    n_1, edges_1 = np.histogram(N_1, bins=x_1)

    x_2 = np.arange(0, biggest + T*lamb)
    n_2 = stats.poisson(T*lamb).pmf(x_2)*size

    print(stats.chisquare(n_1,n_2))

test_N(10, 1, 10**6)