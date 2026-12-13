import numpy as np, pylab as pl

def parabola(x):
    return x**2

x = np.linspace(0,1,10)
h = x[1]-x[0]

area = 0

for element in x:
    area += h*(parabola(element))


print(area)