# lista 10

import numpy as np
import matplotlib.pyplot as plt


# zad 1

def characteristic(data):
    @np.vectorize
    def func(theta):
        return np.mean(np.exp(1j*theta*data))
    return func

def show_characteristic():
    rng = np.random.default_rng()
    t = np.linspace(-10,10,10**4)

    data_1 = rng.normal(1,1,size=10**4)
    func_1 = characteristic(data_1)

    f_1 = np.exp(1j*t-t**2/2)

    plt.plot(t,np.real(f_1), label='teoretyczna')
    plt.plot(t,np.real(func_1(t)), label='próbkowy estymator')
    plt.title('Funkcja charakterystyczna rozkładu N(1,1), część rzeczywista')
    plt.legend()
    plt.show()

    plt.plot(t,np.imag(f_1), label='teoretyczna')
    plt.plot(t,np.imag(func_1(t)), label='próbkowy estymator')
    plt.title('Funkcja charakterystyczna rozkładu N(1,1), część urojona')
    plt.legend()
    plt.show()

    data_2 = rng.gamma(1,1,size=10**4)
    func_2 = characteristic(data_2)

    f_2 = (1-1j*t)**(-1)

    plt.plot(t,np.real(f_2), label='teoretyczna')
    plt.plot(t,np.real(func_2(t)), label='próbkowy estymator')
    plt.title('Funkcja charakterystyczna rozkładu Gamma(1,1), część rzeczywista')
    plt.legend()
    plt.show()

    plt.plot(t,np.imag(f_2), label='teoretyczna')
    plt.plot(t,np.imag(func_2(t)), label='próbkowy estymator')
    plt.title('Funkcja charakterystyczna rozkładu Gamma(1,1), część urojona')
    plt.legend()
    plt.show()

#show_characteristic()


# zad 2

def Poisson_point_process(T, lamb):
    rng = np.random.default_rng()
    t = [0]
    s = 0

    while t[-1] < T:
        s += rng.exponential(1/lamb)
        t.append(s)

    return np.array(t[1:-1])


def Compound_Poisson_process():
    T = 100
    lamb = 10
    rng = np.random.default_rng()

    t_1 = np.append([0],Poisson_point_process(T,lamb))
    N_1 = np.cumsum(np.append([0],rng.normal(size=len(t_1)-1)))

    plt.step(t_1,N_1)
    plt.title(f'Złożony proces Poissona dla T = {T} i skoków z rozkładu N(0,1)', fontweight='bold')
    plt.show()

    vals_1 = np.empty(1000, dtype=float)
    for i in range(np.size(vals_1)):
        t = np.append([0],Poisson_point_process(T,lamb))
        N = np.cumsum(np.append([0],rng.normal(size=len(t)-1)))
        vals_1[i] = N[-1]

    x = np.linspace(-2,2,1000)
    func_1 = characteristic(vals_1)

    f_1 = np.exp(lamb*T*(np.exp(-x**2/2)-1))

    plt.plot(x,f_1, label='teoretyczna')
    plt.plot(x,np.real(func_1(x)), label='próbkowy estymator')
    plt.title('Funkcja charakterystyczna rozkładu J~N(0,1), część rzeczywista')
    plt.legend()
    plt.show()

    T = 10
    lamb = 10

    t_2 = np.append([0],Poisson_point_process(T,lamb))
    N_2 = np.cumsum(np.append([0],rng.standard_cauchy(size=len(t_2)-1)))

    plt.step(t_2,N_2)
    plt.title(f'Złożony proces Poissona dla T = {T} i skoków z rozkładu C(0,1)', fontweight='bold')
    plt.show()

    vals_2 = np.empty(1000, dtype=float)
    for i in range(np.size(vals_1)):
        t = np.append([0],Poisson_point_process(T,lamb))
        N = np.cumsum(np.append([0],rng.standard_cauchy(size=len(t)-1)))
        vals_2[i] = N[-1]

    func_2 = characteristic(vals_2)

    f_2 = np.exp(lamb*T*(np.exp(-np.abs(x))-1))

    plt.plot(x,f_2, label='teoretyczna')
    plt.plot(x,np.real(func_2(x)), label='próbkowy estymator')
    plt.title('Funkcja charakterystyczna rozkładu J~C(0,1), część rzeczywista')
    plt.legend()
    plt.show()

#Compound_Poisson_process()


# zad 3

def ruin(T,lamb):
    rng = np.random.default_rng()

    hit = 0
    for _ in range(10**5):
        t_1 = np.append([0],Poisson_point_process(T,lamb))
        N_1 = np.cumsum(np.append([5], -rng.exponential(size=len(t_1)-1)))
        N_1 += 0.5*t_1

        if np.any(N_1 < 0):
            hit += 1

    return f'Prawdopodobieństwo niewypłacalności wynosi {hit/10**5}'

#print(ruin(1,1))
#print(ruin(3,1))
#print(ruin(5,1))