# lista 7

import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt
import scipy.integrate as integrate


# zad 1

def lamb1(t):
    return np.sin(t) + np.cos(t) + 1.5


def Inhomogeneous_Poisson_point_process(T, func):
    rng = np.random.default_rng()
    t = [0]
    s = 0
    lamb_max = np.max(func(np.linspace(0,T,10**6)))

    while t[-1] < T:
        U = rng.uniform()
        s += rng.exponential(1/lamb_max)

        if U < func(s)/lamb_max:
            t.append(s)

    return np.array(t[1:-1])


def show_Poisson(T, func):
    t = np.array([0] + Inhomogeneous_Poisson_point_process(T,func) + [T])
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

#show_Poisson(10, lamb1)


def N_t1(T, lamb, size):
    N = np.empty(size, dtype=int)
    for i in range(size):
        N[i] = len(Inhomogeneous_Poisson_point_process(T,lamb))

    return N


def show_N(T, func, size):
    N = N_t1(T, func, size)
    big_lamb, err = integrate.quad(func, 0, T)

    x = np.arange(0,max(N)+1)
    f = stats.poisson.pmf(x, big_lamb)

    plt.hist(N, density=True, bins=x, rwidth=0.3, align='left', label=r'histogram częstości dla $N_t$')
    plt.plot(x, f, label='funkcja rozkładu prawdopodobieństwa')
    plt.xticks(x)

    plt.title(r'Porównanie histogrmu częstości $N_t$' + '\n' + r'z funkją rozkładu prawdopodobieństwa dla $X \textasciitilde s \left( \int_0^t \lambda(s) d\operatorname{s} \right)$')
    plt.legend()
    plt.show()

#show_N(10, lamb1, 10**4)


def test_N(T, func, size):
    N = N_t1(T, func, size)
    lamb_max = int(np.max(func(np.linspace(0,T,10**6))))
    big_lamb, err = integrate.quad(func, 0, T)

    biggest = max(N)

    x_1 = np.arange(0, biggest + T*lamb_max + 1)
    n_1, edges_1 = np.histogram(N, bins=x_1)

    x_2 = np.arange(0, biggest + T*lamb_max)
    n_2 = stats.poisson.pmf(x_2, big_lamb)*size

    print(stats.chisquare(n_1,n_2))

#test_N(10, lamb1, 10**3)


# zad 2

def m(t):
    func = lambda x: x**2
    integral, err = integrate.quad(func, 0, t)
    return integral


def inverse_m(t):
    return (3*t)**(1/3)


def Poisson_from_m(T):
    rng = np.random.default_rng()
    N = rng.poisson(m(T))

    U = rng.uniform(size=N)
    return sorted(inverse_m(m(T)*U))


def show_Poisson(T):
    t = np.array([0] + Poisson_from_m(T))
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

#show_Poisson(3)


def N_t2(T, size):
    rng = np.random.default_rng()

    return rng.poisson(m(T), size)


def show_N2(T, func, size):
    N = N_t2(T, size)
    big_lamb = func(T)

    x = np.arange(0,max(N)+1)
    f = stats.poisson.pmf(x, big_lamb)

    plt.hist(N, density=True, bins=x, rwidth=0.3, align='left', label=r'histogram częstości dla $N_t$')
    plt.plot(x, f, label='funkcja rozkładu prawdopodobieństwa')
    plt.xticks(x)

    plt.title(r'Porównanie histogrmu częstości $N_t$' + '\n' + r'z funkją rozkładu prawdopodobieństwa dla $X \textasciitilde Poiss \left( m(t) \right)$')
    plt.legend()
    plt.show()

#show_N2(4, m, 10**7)


def test_N2(T, func, size):
    N = N_t2(T, size)
    lamb_max = func(T)
    big_lamb = func(T)

    biggest = max(N)

    x_1 = np.arange(0, biggest + T*lamb_max + 1)
    n_1, edges_1 = np.histogram(N, bins=x_1)

    x_2 = np.arange(0, biggest + T*lamb_max)
    n_2 = stats.poisson.pmf(x_2, big_lamb)*size

    print(stats.chisquare(n_1,n_2))

#test_N2(5, m, 10**6)


# zad 3

def lamb2(t):
    return np.sin(2*t) + 1

def Sum_of_Poisson(T, func1, func2):
    X = Inhomogeneous_Poisson_point_process(T, func1)
    Y = Inhomogeneous_Poisson_point_process(T, func2)

    Z = sorted(np.append(X,Y))

    t = np.array([0] + Z + [T])
    N = np.array([0] + [i for i in range(len(t)-1)])

    plt.hlines(N[1:], xmin=t[1:], xmax=t[:-1])
    plt.scatter(t,N, color='white', edgecolor='C0', zorder=2)
    plt.scatter(t[:-1],N[1:], zorder=3)

    big_lamb = integrate.quad(func1, 0, T)[0] + integrate.quad(func2, 0, T)[0]

    plt.plot([0,T], [0, big_lamb], color='C1')

    ti = [f't{i}' for i in range(len(t)-1)]
    ti.append('T')

    plt.title(f'Proces Poissona dla T = {T}', fontweight='bold')
    plt.yticks(N,N)
    plt.xticks(t,ti)
    plt.show()

#Sum_of_Poisson(20, lamb1, lamb2)


# zad 4

def Poisson_point_process(T, lamb):
    rng = np.random.default_rng()
    t = [0]
    s = 0

    while t[-1] < T:
        s += rng.exponential(1/lamb)
        t.append(s)

    return np.array(t[1:-1])


def generate_table(x, p, size):
    """p - table in form of [list of numerators, list of denominators]"""
    numerators = np.array(p[0])
    denominators = np.array(p[1])
    lcm = np.lcm.reduce(denominators)
    repeats = lcm*numerators//denominators

    length = sum(repeats)
    table = np.empty(length, dtype=float)
    n = 0
    m = 0
    for i in repeats:
        for _ in range(i):
            table[n] = x[m]
            n += 1
        m += 1

    return np.random.choice(table,size)


def Disjunction_Poisson(T, lamb, p):
    X = Poisson_point_process(T, lamb)
    size = len(X)

    x = [i for i in range(len(p[0]))]
    table = generate_table(x, p, size)

    vals = []
    for i in range(len(p[0])):
        vals.append([X[j] for j in range(size) if table[j]==x[i]])

    plt.suptitle(f'Procesy Poissona dla T = {T}', fontweight='bold')
    for i,val in enumerate(vals):
        plt.subplot(len(vals), 1, i+1)
        t = np.array([0] + val + [T])
        N = np.array([0] + [i for i in range(len(t)-1)])

        plt.hlines(N[1:], xmin=t[1:], xmax=t[:-1])
        plt.scatter(t,N, color='white', edgecolor='C0', zorder=2)
        plt.scatter(t[:-1],N[1:], zorder=3)

        intensity = T*lamb*p[0][i]/p[1][i]
        plt.plot([0,T], [0, intensity], color='C1')

        numerator = p[0][i]
        denominator = p[1][i]
        plt.text(T-20, 10, r'$p_k(t)=$' + f'{numerator}/{denominator}')
        
    plt.show()

Disjunction_Poisson(100,3,[[1,1,1],[2,4,4]])