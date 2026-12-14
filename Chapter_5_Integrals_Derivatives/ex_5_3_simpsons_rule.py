
import pylab as pl
import numpy as np


def func1(x):
    return x**4 - 2 * x + 1


def simpsons_integral(func, x_values):
    """Perform an integral in the range (a, b)
    using Simpson's rule.
    """
    h = x_values[1] - x_values[0]
    a = x_values[0]
    b = x_values[-1]

    n = len(x_values) - 1

    if n % 2 != 0:
        raise ValueError("N must be even")

    int_value = func(a) + func(b)

    for k in range(1, n, 2):
        int_value += 4 * func(a + k * h)

    for k in range(2, n, 2):
        int_value += 2 * func(a + k * h)

    return (h / 3) * int_value


y = simpsons_integral(func1, np.linspace(0, 2, 101))
print(y)

pl.plot(
    np.array(range(-20, 20)),
    func1(np.array(range(-20, 20)))
)

# pl.show()
