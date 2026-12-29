"""Independent linear field and finite-arm integrals. Requires only SymPy and mpmath."""

import itertools
import sys

import mpmath as mp
import sympy as sp


def tensor():
    d, g = sp.symbols("d g", real=True)
    for direction in [(0, 0, 1), (sp.Rational(1, 3), sp.Rational(2, 3), -sp.Rational(2, 3))]:
        n = sp.Matrix(direction)
        wave = sp.Matrix([1, *(-d*n)])
        metric = sp.diag(2, 2*g, 2*g, 2*g)
        gauge = sp.Matrix([1, *(d*n)])
        mirror = sp.simplify(metric-wave*gauge.T-gauge*wave.T)
        response = g*sp.eye(3)+d**2*n*n.T
        assert mirror[0, :] == sp.zeros(1, 4)
        assert sp.simplify(mirror[1:, 1:]-2*response) == sp.zeros(3, 3)

        def riemann(h):
            return sp.Matrix(3, 3, lambda i, j: (
                wave[i+1]*wave[0]*h[0, j+1]+wave[j+1]*wave[0]*h[i+1, 0]
                -wave[i+1]*wave[j+1]*h[0, 0]-wave[0]**2*h[i+1, j+1])/2)

        for h in [metric, mirror]:
            assert sp.simplify(riemann(h)+response) == sp.zeros(3, 3)
        transverse = sp.eye(3)-n*n.T
        tt = transverse*response*transverse-sp.trace(transverse*response)*transverse/2
        assert sp.simplify(tt) == sp.zeros(3, 3)
        assert sp.simplify(response[0, 0]-response[1, 1]
                           -d**2*(n[0]**2-n[1]**2)) == 0
        if direction[2] == 1:
            plus = sp.diag(1, -1, 0)
            assert transverse*plus*transverse == plus and (transverse*plus).trace() == 0
            assert plus[0, 0]-plus[1, 1] == 2
    assert (response[0, 1]/d**2).simplify() != 0
    print("curvature, gauge and transverse projections verified")


def transfer(z, u):
    def term(length, center):
        return mp.sinc(length*z/2)*mp.exp(-1j*z*center/2)

    return (term(1-u, 3+u)+term(1+u, 1+u))/2


def test(z, d, cosine):
    u = d*cosine
    exact = transfer(z, u)
    direct = mp.quad(lambda x: mp.exp(-1j*z*(2-(1-u)*x))+
                     mp.exp(-1j*z*(1+u)*x), [0, 1])/2
    error = abs(direct-exact)
    assert error < 1e-25
    change = abs(exact*mp.exp(1j*z)-1)
    assert change <= abs(u*z)/2+z*z*(1+u*u)/6+mp.mpf("1e-26")
    return change, error


if __name__ == "__main__":
    mp.mp.dps = 35
    tensor()
    if sys.argv[1:] == ["primary"]:
        angles, speeds = [-1, 0, 1], [1]
    elif sys.argv[1:] == ["reserve"]:
        angles, speeds = [-.91, -.375, .3, .67, .98], [.5, 1, 2]
    else:
        raise SystemExit("choose primary or reserve")
    rows = []
    for length, frequency, speed, cosine in itertools.product(
            ["3000", "3995.15"], [0, 40, 96, 220], speeds, angles):
        z = 2*mp.pi*frequency*mp.mpf(length)/299792458
        change, error = test(z, mp.mpf(speed), mp.mpf(cosine))
        rows.append((change, error))
    print("finite-arm checks", len(rows), "max change %.7g quadrature error %.3g" %
          (max(x[0] for x in rows), max(x[1] for x in rows)))
