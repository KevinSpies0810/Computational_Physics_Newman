import numpy as np
import pylab as pl
from ex_5_3_simpsons_rule import simpsons_integral


def J_m(x_value, m):
    """Returns the value J_m(x)
    for the specified x value"""

    #theta = np.arange(0, np.pi, 1001)
    def integrand(theta):
        return np.cos(m * theta - x_value * np.sin(theta))

    return simpsons_integral(integrand, np.linspace(0, np.pi, 1001))
    


def main():
    x = np.linspace(0, 20, 1001)
    y_m0 = J_m(x, 0)
    y_m1 = J_m(x, 1)
    y_m2 = J_m(x, 2)
    pl.plot(x, y_m0, label="m = 0")
    pl.plot(x, y_m1, label="m = 1", linestyle="--")
    pl.plot(x, y_m2, label="m = 2", linestyle=":")
    pl.legend()
    pl.xlabel("x")
    pl.title("Bessel functions for m = 0, 1, 2")
    pl.ylabel("$J_m(x)$", rotation=0, loc="top")
    pl.grid()
    pl.show()

if __name__ == "__main__":
    main()