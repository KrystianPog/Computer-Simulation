# lista 9

import numpy as np
import matplotlib.pyplot as plt


# zad 1

def zad_1a(lamb, array):
    rng = np.random.default_rng()

    N = rng.poisson(lamb*len(array))
    vals = rng.choice(array, N)
    
    plt.hist(vals, bins=len(array), density=True)
    plt.xticks(array)
    plt.show()

#zad_1a(20, np.array([i+1 for i in range(10)]))

def zad_1b(x0, y0, z0, a, lamb):
    rng = np.random.default_rng()

    n = a**3

    N = rng.poisson(lamb*n)
    vals = a*rng.random(size=(3,N)) - a/2

    fig = plt.figure()
    ax = fig.add_subplot(projection='3d')
    ax.scatter(xs=vals[0,:]+x0, ys=vals[1,:]+y0, zs=vals[2,:]+z0)
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    plt.show()

#zad_1b(3, 5, 1, 3, 100)

def zad_1c(x0, y0, r, lamb):
    rng = np.random.default_rng()

    n = np.pi*r**2

    N = rng.poisson(lamb*n)
    vals = np.empty((2,N))

    hit = 0
    while hit < N:
        x,y = rng.uniform(-1,1,2)

        if x**2 + y**2 <= 1:
            vals[0,hit] = x
            vals[1,hit] = y
            hit += 1

    plt.gca().set_aspect('equal')
    plt.scatter(r*vals[0,:]+x0, r*vals[1,:]+y0)
    plt.show()

#zad_1c(2,3,2,40)


# zad 2

def zad_2(x0, y0, r, lamb):
    rng = np.random.default_rng()

    n = np.pi*r**2

    N = rng.poisson(lamb*n)
    vals = np.empty((2,N))

    hit = 0
    while hit < N:
        x,y = rng.uniform(-1,1,2)

        if x**2 + y**2 <= 1:
            vals[0,hit] = x
            vals[1,hit] = y
            hit += 1

    func = lambda x,y: lamb*np.exp(-np.abs(x**2+y**2))
    lamb_max = lamb

    new_x = []
    new_y = []
    for x,y in zip(vals[0,:],vals[1,:]):
        U = rng.random()

        if U <= func(x,y)/lamb_max:
            new_x = np.append(new_x,x)
            new_y = np.append(new_y,y)

    plt.gca().set_aspect('equal')
    plt.scatter(r*new_x+x0, r*new_y+y0)
    plt.show()

#zad_2(1,2,5,100)


# zad 3

def zad_3(r, lamb):
    rng = np.random.default_rng()

    n = np.pi*r**2
    N = rng.poisson(lamb*n)

    fig = plt.figure()
    ax = fig.add_subplot()

    for _ in range(10):
        vals = np.empty((2,N))

        hit = 0
        while hit < N:
            x,y = rng.uniform(-1,1,2)

            if x**2 + y**2 <= 1:
                vals[0,hit] = x
                vals[1,hit] = y
                hit += 1

        while True:
            x0,y0 = rng.uniform(-1,1,2)

            if x0**2 + y0**2 <= (1-r)**2:
                break

        plt.gca().set_aspect('equal')
        ax.scatter(r*vals[0,:]+x0, r*vals[1,:]+y0, s=1)
        circle = plt.Circle((0,0), 1, color='r', fill=False)
        ax.add_patch(circle)

    plt.show()

#zad_3(0.1,10000)