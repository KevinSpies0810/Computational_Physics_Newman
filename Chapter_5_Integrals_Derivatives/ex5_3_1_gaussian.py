import pylab as pl
import numpy as np
from ex_5_3_simpsons_rule import simpsons_integral


def gaussian(x):
    return np.exp(- x**2)


def main():
    x = np.arange(0, 2.1, 0.1)
    gauss_values = gaussian(x)
    gauss_int = simpsons_integral(gaussian, x)
    pl.plot(x, gauss_values)
    pl.xlabel("x")
    pl.ylabel("$y = \int_0^x e^{-t^2}\,dt$")
    pl.grid()
    pl.title("Gaussian integral")
    pl.show()
    print(gauss_int)


if __name__ == "__main__":
    main()
