# lista 5

import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats
import time


# zad 1

def Box_Muller(mi, sigma, size):
    values = np.empty(size)
    U1 = np.random.uniform(0,1,size//2)
    U2 = np.random.uniform(0,1,size//2)

    for i,j,k in zip(U1,U2,range(size//2)):
        values[2*k] = np.sqrt(-2*np.log(i))*np.cos(2*np.pi*j)
        values[2*k+1] = np.sqrt(-2*np.log(i))*np.sin(2*np.pi*j)

    return values*sigma + mi

def test_Box_Muller(mi, sigma, size):
    start = time.time()
    X = Box_Muller(mi, sigma, size)
    end = time.time() - start

    print(f'Czas generacji dla metody Boxa-Mullera: {end}s')

    Y = np.random.normal(mi, sigma, size)
    Z = (X - mi)/sigma

    print(f'Test Kołmogorowa-Smiernowa: {stats.ks_2samp(X,Y)}')
    print(f'Test Jarque-Bera: {stats.jarque_bera(Z)}')
    print(f'Test Shapiro-Wilk: {stats.shapiro(X)}\n')

def Marsagl(mi, sigma, size):
    values = np.empty(size)

    for i in range (size//2):
        R = 2
        while R > 1:
            U1 = np.random.uniform(-1,1)
            U2 = np.random.uniform(-1,1)
            R = U1**2 + U2**2

        values[2*i] = np.sqrt(-2*np.log(R)/R)*U1
        values[2*i+1] = np.sqrt(-2*np.log(R)/R)*U2

    return values*sigma + mi

def test_Marsagl(mi, sigma, size):
    start = time.time()
    X = Marsagl(mi, sigma, size)
    end = time.time() - start

    print(f'Czas generacji dla metody Marsaglii: {end}s')

    Y = np.random.normal(mi, sigma, size)
    Z = (X-mi)/sigma

    print(f'Test Kołmogorowa-Smiernowa: {stats.ks_2samp(X,Y)}')
    print(f'Test Jarque-Bera: {stats.jarque_bera(Z)}')
    print(f'Test Shapiro-Wilk: {stats.shapiro(X)}\n')

#test_Box_Muller(1, 6, 10**6)
#test_Marsagl(1, 6, 10**6)


# zad 2

def show_Multivariate_Normal(mean, cov_matrix, size):
    n = len(cov_matrix)

    if n == 2:
        I = np.identity(n)
        A = np.linalg.cholesky(cov_matrix)

        sample = np.random.multivariate_normal([0,0], I, size)
        sample = sample*A + mean

        fig = plt.figure(figsize=(10,5))

        ax_1 = fig.add_subplot(131)
        ax_1.plot(sample[:,0], sample[:,1], 'o')
        ax_1.set_title('Dane wygenerowane z rozkładu')


        x = np.linspace(mean[0]-3*cov_matrix[0,0], mean[0]+3*cov_matrix[0,0], 100)
        y = np.linspace(mean[1]-3*cov_matrix[1,1], mean[1]+3*cov_matrix[1,1], 100)
        X, Y = np.meshgrid(x, y)

        empirical_cdf = np.empty_like(X)
        for i in range(100):
            for j in range(100):
                empirical_cdf[i,j] = np.mean((sample[:,0] <= X[i,j]) & (sample[:,1] <= Y[i,j]))

        ax_2 = fig.add_subplot(132, projection='3d')
        ax_2.plot_surface(X, Y, empirical_cdf)
        ax_2.set_title('Dystrybuanta empiryczna')


        Z = stats.gaussian_kde(sample.T)
        empirical_kde = Z(np.array([X.ravel(),Y.ravel()]))
        empirical_kde = empirical_kde.reshape(100,100)

        ax_3 = fig.add_subplot(133, projection='3d')
        ax_3.plot_surface(X, Y, empirical_kde)
        ax_3.set_title('Gęstość empiryczna')

        plt.show()

    if n == 3:
        I = np.identity(n)
        A = np.linalg.cholesky(cov_matrix)

        sample = np.random.multivariate_normal([0,0,0], I, size)
        sample = sample*A + mean

        X, Y, Z = sample[:,0], sample[:,1], sample[:,2]
        R = abs(X-mean[0]) + abs(Y-mean[1]) + abs(Z-mean[2])

        fig = plt.figure()

        ax_1 = fig.add_subplot(111, projection='3d')
        ax_1.scatter(X, Y, Z, cmap='Blues_r', c=R)
        ax_1.set_title('Chmura punktów wygenerownych z rozkładu')

        plt.show()

A = np.matrix('4 1; 1 3')
#show_Multivariate_Normal([1,2], A, 1000)

B = np.matrix('2 -0.5 1; -0.5 2.25 0; 1 0 2')
#show_Multivariate_Normal([1,2,3], B, 1000)

C = np.matrix('3 -0.25 -0.5; -0.5 2.25 1.5; -0.5 1.5 1.25')
#show_Multivariate_Normal([1,2,3], C, 1000)