import numpy as np

def f_x(x):
    return x*(x-1)

def derivative(x0, delta):
    return (f_x(x0+delta)-f_x(x0))/delta

deltas = [1e-2,1e-4,1e-6,1e-8,1e-10,1e-12,1e-14]
numeric_derivates = [derivative(1,dels) for dels in deltas]
print(numeric_derivates)