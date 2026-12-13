import numpy as np

# def y_x(x):
#     return np.sqrt(1-x**2)

n = np.linspace(-1,1,1000000)
h = n[10]-n[9]

def semi_circle(x):
    return np.sqrt(1-x**2)

sum_pi = 0

for i in n:
    sum_pi += h*semi_circle(i)

print(sum_pi)
print()
print(np.abs(sum_pi-np.pi/2))