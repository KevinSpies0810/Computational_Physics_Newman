def factorial(number:float):
    result = 1
    i = number
    while i >= 1:
        result *= i
        i -= 1
    return result

def factorial_ints(number:int):
    result = 1
    i = number
    while i >= 1:
        result *= i
        i -= 1
    return result

import numpy as np

x = 10/3
print(np.round(x,15)==3.333333333333333)
