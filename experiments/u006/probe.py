"""Motion under a measured array of accelerations in external units."""
import math

import numpy as np
from scipy.integrate import solve_ivp


def weights(x, degree):
    i = math.floor(x)
    s = x-i
    if degree == 1:
        return i, (1-s, s)
    if degree != 5:
        raise ValueError(degree)
    a, b, c, d, e, f = s+2, s+1, s, s-1, s-2, s-3
    return i-2, (-b*c*d*e*f/120, a*c*d*e*f/24, -a*b*d*e*f/12,
                 a*b*c*e*f/12, -a*b*c*d*f/24, a*b*c*d*e/120)


class Meter:
    def __init__(self, values, degree):
        n = len(values)
        if n % 2 == 0 or values.shape != (n, n, n, 3):
            raise ValueError("need odd cube with three channels")
        self.degree = degree
        self.shift = n//2
        self.values = values

    def __call__(self, position):
        a, u = weights(position[0], self.degree)
        b, v = weights(position[1], self.degree)
        c, w = weights(position[2], self.degree)
        n = self.degree+1
        if min(a, b, c) < -self.shift or max(a, b, c)+n-1 > self.shift:
            raise ValueError(f"probe outside available samples at {position}")
        i, j, k = self.shift+a, self.shift+b, self.shift+c
        local = self.values[i:i+n, j:j+n, k:k+n]
        return np.einsum("i,j,k,ijkc->c", u, v, w, local)


def evolve(meter, initial, duration, max_step, events=(), method="DOP853", rtol=2e-10):
    def derivative(_, state):
        return np.concatenate((state[3:], meter(state[:3])))

    result = solve_ivp(derivative, (0, duration), initial, method=method, max_step=max_step,
                       rtol=rtol, atol=rtol*np.array([.1]*3 + [1e-5]*3),
                       events=events, dense_output=True)
    if not result.success:
        raise ValueError(result.message)
    return result
