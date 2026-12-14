import numpy as np
import pylab as pl


def polynomial(x):
    return x**4-2*x+1


def sin(x):
    return np.sin(x)

def trapezoid_integral(func, interval):
    h = interval[1] - interval[0]
    a = interval[0]
    b = interval[-1]
    N = len(interval)

    int_sum = h * 1/2 * (func(a) + func(b))
    for k in range(1, N - 1):
        int_sum += h * func(a + k * h)

    return int_sum

x = np.linspace(0,2,10000) #Bei 10k Stützstellen akkurat bis auf 5 dec.
n = trapezoid_integral(polynomial, x)
n2 = trapezoid_integral(sin, x)
print(f"{n:.5f}")
