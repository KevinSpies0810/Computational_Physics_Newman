import numpy as np

def quadratic_solve(a,b,c):
    a_pos = (-b+np.sqrt(b**2-4*a*c))/(2*a)
    a_neg = (-b-np.sqrt(b**2-4*a*c))/(2*a)
    return float(a_pos), float(a_neg)

print(quadratic_solve(0.001,1000,0.001))

def quadratic_solve_2(a,b,c):
    x_pos = 2*c/(-b+np.sqrt(b**2-4*a*c))
    x_neg = 2*c/(-b-np.sqrt(b**2-4*a*c))
    return float(x_pos), float(x_neg)

print(quadratic_solve_2(0.001,1000,0.001))
