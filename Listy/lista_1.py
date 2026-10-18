# lista 1

import matplotlib.pyplot as plt
import numpy as np


# zad 1

def LCG_1(x_0, alfa, beta, n):
    vector = [beta*x_0]
    for i in range(0, n):
        vector.append((beta*vector[i]+alfa)%(2*np.pi))
    return vector

def draw_LCG(vector):
    vector = [vector[100*i] for i in range(int(np.floor(len(vector)/100)))]
    plt.scatter([i for i in range(len(vector))], vector)
    plt.show()

#draw_LCG(LCG_1(1, 1, 2, 10**5))

def LCG_2(x_0, alfa, beta, p, n):
    vector = [int(beta*x_0)]
    for i in range(0, n):
        vector.append(int((beta*vector[i]+alfa)%(p)))
    return vector

#draw_LCG(LCG_2(1, 0, 7**5, 2**31-1, 10**5))


# zad_2

def change_base(number, base):
    numbers = []
    if number==0:
        return [0]
    while number:
        numbers.append(int(number%base))
        number = number // base

    return numbers

def quasirandom(base, n):
    numbers = [change_base(i, base) for i in range(n)]
    new_numbers = []
    for number in numbers:
        new_number = []
        number.insert(0,0)
        for power,digit in enumerate(number):
            new_number.append(digit*base**(-power))
        new_numbers.append(sum(new_number))

    return new_numbers

def draw(base, n):
    x = [i for i in range(n)]
    y = quasirandom(base, n)
    plt.scatter(x,y)
    plt.show()

#draw(2,1000)


# zad_3

def pi(n):
    random_1 = LCG_2(1, 0, 7**5, 2**31-1, 2*n)
    random_2 = quasirandom(2, n)
    random_3 = quasirandom(3, n)
    random_4 = []
    for i in range(int(np.ceil(np.sqrt(n)))):
        for j in range(int(np.ceil(np.sqrt(n)))):
            random_4.append([i/np.sqrt(n), j/np.sqrt(n)])

    hit = 0
    for i in range(n):
        if ((random_1[2*i]/2**31-1)**2+(random_1[2*i+1]/2**31-1)**2 <= 1):
            hit += 1
    print(f'pi dla LCG: {hit*4/n}')

    hit = 0
    for i in range(len(random_2)):
        if(random_2[i]**2+random_3[i]**2 <= 1):
            hit += 1
    print(f'pi dla ciągu Haltona: {hit*4/n}')

    hit = 0
    for i in range(len(random_4)):
        if(random_4[i][0]**2+random_4[i][1]**2 <= 1):
            hit += 1
    print(f'pi dla liczb wybieranych równomiernie z kwadratu: {hit*4/n}')

#pi(10**6)


# zad_4

def needle(l, n):
    center = np.random.rand(n)
    alfa = np.random.rand(n)*np.pi

    total = 0
    for i in range(len(center)):
        right = center[i] + np.sin(alfa[i])*l/2
        left = center[i] - np.sin(alfa[i])*l/2

        if right > 1 or left < 0:
            total += 1

    return f'pi dla Igły Buffona: {(2*l)/(total/n)}'

#print(needle(0.5, 10**6))