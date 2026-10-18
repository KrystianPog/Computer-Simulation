# lista 11

import numpy as np
import matplotlib.pyplot as plt


# zad 1

def Brownian_motion(t_delta, dim):
    rng = np.random.default_rng()
    B = np.empty(dim, dtype=np.ndarray)

    for i in range(dim):
        B[i] = np.cumsum(rng.normal(0,t_delta))

    return B

def show_Brownian_motion():
    B_1 = Brownian_motion([1]*10**4,1)

    plt.plot(np.cumsum([1]*10**4), B_1[0])
    plt.title('Ruch Browna')
    plt.show()

    B_2 = Brownian_motion([1]*10**4,2)

    plt.plot(B_2[0], B_2[1])
    plt.title('Ruch Browna 2D')
    plt.show()

    B_3 = Brownian_motion([1]*10**4,3)

    fig = plt.figure()
    ax = plt.axes(projection='3d')
    ax.plot3D(B_3[0], B_3[1], B_3[2])
    ax.set_title('Ruch Browna 3D')
    plt.show()

#show_Brownian_motion()


# zad 2

def Mean_squared_error(t_delta, dim):
    B = Brownian_motion(t_delta, dim)
    MSE = np.mean((B)**2)

    t_vec = np.cumsum(t_delta)

    plt.plot(t_vec, MSE)
    plt.plot([t_vec[0], t_vec[-1]], [t_vec[0], t_vec[-1]])
    plt.title('Wariancja ruchu Browna')
    plt.show()

#Mean_squared_error([1]*10**4,10**4)


# zad 3

def show_iter_log(t_delta, dim):
    t = np.cumsum(t_delta)

    for _ in range(10):
        B = Brownian_motion(t_delta, dim)
        plt.plot(t,B[0])

    high = np.sqrt(2*t[3:]*np.log(np.log(t[3:])))
    plt.plot(t[3:],high)

    low = -np.sqrt(2*t[3:]*np.log(np.log(t[3:])))
    plt.plot(t[3:],low)
    plt.show()

#show_iter_log([1]*10**6,1)


# zad 4

def Levy_gamma(t_delta, dim):
    rng = np.random.default_rng()
    L = np.empty(dim, dtype=np.ndarray)

    for i in range(dim):
        L[i] = np.cumsum(rng.gamma(t_delta,1))

    return L

def show_Levy_gamma(t_delta, dim):
    t = np.cumsum(t_delta)
    L = Levy_gamma(t_delta, dim)

    plt.plot(t,L[0])
    plt.title("Proces gamma")
    plt.show()

#show_Levy_gamma([1]*10**3,1)


def Levy_variance_gamma(t_delta, dim):
    rng = np.random.default_rng()
    L = np.empty(dim, dtype=np.ndarray)

    for i in range(dim):
        L[i] = np.cumsum(rng.normal(0,rng.gamma(t_delta,1)))

    return L

def show_Levy_variance_gamma(t_delta, dim):
    t = np.cumsum(t_delta)
    L = Levy_variance_gamma(t_delta, dim)

    plt.plot(t,L[0])
    plt.title("Proces variance gamma")
    plt.show()

#show_Levy_variance_gamma([1]*10**5,1)


def stable(alpha, size):
    rng = np.random.default_rng()
    U = rng.uniform(-0.5,0.5,size)
    W = rng.exponential(1,size)

    return (np.sin(alpha*U)/(np.cos(U))**(1/alpha))*(np.cos((1-alpha)*U)/W)**((1-alpha)/alpha)

def Levy_stable(alpha, t_delta, dim):
    L = np.empty(dim, dtype=np.ndarray)

    for i in range(dim):
        L[i] = np.cumsum(stable(alpha, size=len(t_delta))*t_delta)

    return L

def show_Levy_stable(alpha, t_delta, dim):
    t = np.cumsum(t_delta)
    L = Levy_stable(alpha, t_delta, dim)

    plt.plot(t,L[0])
    plt.title(r"Proces stabilny dla $\alpha = $" + f'{alpha}')
    plt.show()

#show_Levy_stable(0.5,[1]*10**3,1)