# lista 2

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats
import scipy.special
import time


# zad 1

def expon(lamb, size):
    return -np.log(np.random.rand(size))/lamb

def time_expon(lamb, size):
    start = time.time()
    expon(lamb,size)
    end = time.time() - start
    return f'Czas generacji {size} liczb z rozkładu wykładniczego to {end}s'

def show_expon(x, lamb, size):
    y = np.random.exponential(1/lamb,size)

    print(stats.ks_2samp(x,y))

    z = np.linspace(0,10,size)
    F = stats.expon(0,1/lamb).cdf(z)
    f = stats.expon(0,1/lamb).pdf(z)

    plt.title('Rozkład wykładniczy')
    plt.plot(z,F, label='teoretyczna dystrybuanta')
    sns.ecdfplot(x, label='empiryczna dystrybuanta')
    plt.legend()
    plt.show()

    plt.title('Rozkład wykładniczy')
    plt.plot(z,f, label='teoretyczna gęstość')
    sns.kdeplot(x, clip=[0,10], label='empiryczna gęstość')
    plt.legend()
    plt.show()

#print(time_expon(2,10**6))
#show_expon(expon(2,10**6),2,10**6)


def normal(mi, sigma, size):
    return scipy.special.erfinv(2*np.random.rand(size)-1)*sigma*np.sqrt(2) + mi

def time_normal(mi, sigma, size):
    start = time.time()
    normal(mi,sigma,size)
    end = time.time() - start
    return f'Czas generacji {size} liczb z rozkładu normalnego to {end}s'

def show_normal(x, mi, sigma, size):
    y = np.random.normal(mi,sigma,size)

    print(stats.ks_2samp(x,y))

    z = np.linspace(-10+mi,10+mi,size)
    F = stats.norm(mi,sigma).cdf(z)
    f = stats.norm(mi,sigma).pdf(z)

    plt.title('Rozkład normalny')
    plt.plot(z,F, label='teoretyczna dystrybuanta')
    sns.ecdfplot(x, label='empiryczna dystrybuanta')
    plt.legend()
    plt.show()

    plt.title('Rozkład normalny')
    plt.plot(z,f, label='teoretyczna gęstość')
    sns.kdeplot(x, label='empiryczna gęstość')
    plt.legend()
    plt.show()

#print(time_normal(2,3,10**6))
#show_normal(normal(2,3,10**3),2,3,10**3)


def cauchy(mi, gamma, size):
    return np.tan(np.pi*(np.random.rand(size)-0.5))*gamma + mi

def time_cauchy(mi, gamma, size):
    start = time.time()
    cauchy(mi,gamma,size)
    end = time.time() - start
    return f"Czas generacji {size} liczb z rozkładu Cauchy'ego to {end}s"

def show_cauchy(x, mi, gamma, size):
    y = gamma*np.random.standard_cauchy(size) + mi

    print(stats.ks_2samp(x,y))

    z = np.linspace(-10+mi,10+mi,size)
    F = stats.cauchy(mi,gamma).cdf(z)
    f = stats.cauchy(mi,gamma).pdf(z)

    plt.title("Rozkład Cauchy'ego")
    plt.plot(z,F, label='teoretyczna dystrybuanta')
    sns.ecdfplot(x, label='empiryczna dystrybuanta')
    plt.xlim(-10+mi,10+mi)
    plt.legend()
    plt.show()

    plt.title("Rozkład Cauchy'ego")
    plt.plot(z,f, label='teoretyczna gęstość')
    sns.kdeplot(x, clip=[-10+mi,10+mi], label='empiryczna gęstość')
    plt.xlim(-10+mi,10+mi)
    plt.legend()
    plt.show()

#print(time_cauchy(3,5,10**6))
#show_cauchy(cauchy(3,5,10**3),3,5,10**3)


# zad 2

def geometric(p, size):
    return np.ceil(np.log(np.random.rand(size))/np.log(1-p))

def time_geometric(p, size):
    start = time.time()
    geometric(p,size)
    end = time.time() - start
    return f'Czas generacji {size} liczb z rozkładu geometrycznego to {end}s'

def show_geometric(x, p, size):
    y = np.random.geometric(1-p, size)

    statistic, pvalue, dof, expected_freq = stats.chi2_contingency((x,y))
    print(f'ChisquaredResoult(statistic={statistic}, pvalue={pvalue})')

    z = np.linspace(0,40,size)
    F = stats.geom(p).cdf(z)

    plt.title('Rozkład geometryczny')
    plt.step(z,F, label='teoretyczna dystrybuanta')
    sns.ecdfplot(x, label='empiryczna dystrybuanta')
    plt.legend()
    plt.show()

#print(time_geometric(0.2,10**6))
#show_geometric(geometric(0.2,10**3),0.2,10**3)


def poisson(lamb, size):
    X = np.empty(size, dtype=float)
    for i in range(size):
        j = 0
        p = np.exp(-lamb)
        F = p
        U = np.random.rand()
        while U > F:
            p *= (lamb/(j+1))
            F += p
            j += 1

        X[i] = j

    return X

def time_poisson(lamb, size):
    start = time.time()
    poisson(lamb,size)
    end = time.time() - start
    return f'Czas generacji {size} liczb z rozkładu Poissona to {end}s'

def show_poisson(x, lamb, size):
    y = np.random.poisson(lamb, size)

    statistic, pvalue, dof, expected_freq = stats.chi2_contingency((x,y))
    print(f'ChisquaredResoult(statistic={statistic}, pvalue={pvalue})')

    z = np.linspace(0,15,size)
    F = stats.poisson(lamb).cdf(z)

    plt.title("Rozkład Poissona")
    plt.step(z,F, label='teoretyczna dystrybuanta')
    sns.ecdfplot(x, label='empiryczna dystrybuanta')
    plt.legend()
    plt.show()

#print(time_poisson(4,10**6))
#show_poisson(poisson(4,10**3),4,10**3)


# zad 3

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

def show_table(x):
    plt.title('Dystrybuanta empiryczna dla wartości wygenerowanych \n za pomocą metody tablicowej')
    sns.ecdfplot(x)
    plt.show()


#print(generate_table([3,5,7,9], [[2,1,1,1],[3,9,9,9]], 100))
#show_table(generate_table([3,5,7,9], [[2,1,1,1],[3,9,9,9]], 100))