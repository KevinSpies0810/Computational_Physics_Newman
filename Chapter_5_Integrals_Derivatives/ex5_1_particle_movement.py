import numpy as np
import pylab as pl


def trapezoidal_integral(x_values, y_values):
    """Integrates a set of data points according to the
    trapezoidal rule"""
    N = len(x_values)-1
    a = x_values[0]
    b = x_values[-1]
    h = (b - a) / N
    int_value = 0
    int_steps = [0]

    for i in range(N):
        int_value += h * 0.5 * (y_values[i] + y_values[i+1])
        int_steps.append(int_value)
    return (int_value, int_steps)

def main():
    data = np.loadtxt("cpresources/velocities.txt", dtype=float)
    np.set_printoptions(precision=4, suppress=True)

    t = data[:,0]
    vx = data[:,1]
    total_distance = trapezoidal_integral(t, vx)[0]
    distance_over_time = trapezoidal_integral(t, vx)[1]

    pl.plot(t, distance_over_time, label="x(t)")
    pl.plot(t, vx, label="v(t)")
    pl.xlabel("t in s")
    pl.legend()
    pl.title("Velocity and distance over time")
    pl.grid()
    pl.show()

if __name__ == "__main__":
    main()
