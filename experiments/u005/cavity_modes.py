"""U-005c.03. Supported clock eigenfrequencies from a position-dependent time coefficient."""

import argparse
import math

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def ends(U, length):
    def locator(x):
        return quad(lambda z: math.exp(U(z)), 0, x, epsabs=1e-13)[0]
    return tuple(brentq(lambda x: locator(x)-direction*length/2,
                         -length, length, xtol=1e-14) for direction in (-1, 1))


def raw(U, left, right, count):
    # Symmetric operator W^-1/2 (-Dxx) W^-1/2, Dirichlet at the endpoints.
    x = np.linspace(left, right, count+1)[1:-1]
    inv = np.exp(-2*np.array(list(map(U, x))))
    h = (right-left)/count
    lam = eigh_tridiagonal(2*inv**2, -inv[1:]*inv[:-1], eigvals_only=True,
                           select="i", select_range=(0, 2), lapack_driver="stebz")
    return np.sqrt(lam)/h


def frequencies(U, left, right):
    low, mid, hi = [raw(U, left, right, n) for n in (128, 256, 512)]
    order = np.log2(abs((mid-low)/(hi-mid)))
    require(min(order) > 1.98 and max(order) < 2.02, "convergence")
    extrapolated = (4*hi-mid)/3
    other = (4*mid-low)/3
    return extrapolated, order, max(abs(other/extrapolated-1))


def shoot(U, left, right, estimates):
    def terminal(w):
        def system(x, y):
            return y[1], -(w*w)*math.exp(4*U(x))*y[0]
        out = solve_ivp(system, (left, right), (0., 1.), method="DOP853",
                        atol=1e-14, rtol=2e-13, max_step=(right-left)/40)
        require(out.success, "shooting")
        return out.y[0, -1]
    return np.array([brentq(terminal, w*.94, w*1.06, xtol=1e-14) for w in estimates])


def uniform():
    k = np.arange(1, 4)*np.pi
    errors = []
    for u in (0, .01, .2):
        a = math.exp(-u)
        for scale in (a, 1.):
            w, _, _ = frequencies(lambda x: u, -scale/2, scale/2)
            fixed, _, _ = frequencies(lambda x: 0., -scale/2, scale/2)
            errors += [max(abs(w/k-a*a/scale)), max(abs(fixed/k-1/scale))]
    require(max(errors) < 1e-8, "uniform")
    print("constant checks", 3*len(errors), "worst", max(errors))


def compare(radius):
    modes = np.arange(1, 4, dtype=float)
    a = math.exp(-1/radius)
    checks = []
    for direction in ("radial", "tangent"):
        if direction == "radial":
            U = lambda x: 1/(radius+x)
            d2, d11 = 2/radius**3, 1/radius**4
        else:
            U = lambda x: 1/math.hypot(x, radius)
            d2, d11 = -1/radius**3, 0.
        leading = a*a*(-d2/24+(d2-d11)/(2*(np.pi*modes)**2))
        print(f"{radius} {direction} prediction", *[f"{x:+.9g}" for x in leading])
        residual = []
        for length in (1., 2., 4.):
            left, right = ends(U, length)
            w, order, extrap = frequencies(U, left, right)
            delta = w*length/(modes*np.pi*a)-1
            optical = quad(lambda z: math.exp(2*U(z)), left, right, epsabs=1e-13)[0]
            ray = length/(optical*a)-1
            residual.append(delta)
            print(" ", length, "point differences", *[f"{x:+.9g}" for x in delta],
                  f"ray {ray:+.9g} order {min(order):.5f} to {max(order):.5f} "
                  f"Richardson delta {extrap:.3g}")
            require(extrap < 1e-8, "solver drift")
            if length == 1:
                # Bracket around flat-space eigenvalues. No grid frequencies used.
                s = shoot(U, left, right, np.pi*modes*a/length)
                err = max(abs(s/w-1))
                require(err < 1e-8, "shooting agreement")
                print("  shooting discrepancy", err)
        ratios = np.abs(residual[1]/residual[0])
        miss = np.abs(residual[0]/leading-1)
        print("  quadratic ratios", ratios, "max relative coefficient discrepancy", max(miss))
        checks += [min(ratios) > 3.5 and max(ratios) < 4.5, max(miss) < .03]
    print("scored" if radius == 20 else "development", radius, "decisions", *map(bool, checks))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    args = parser.parse_args()
    uniform()
    compare(8)
    if args.mode == "reserve":
        compare(20)
