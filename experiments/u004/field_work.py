"""Independent work and radiation calculations for finite compact sources."""

import argparse
from functools import lru_cache

import numpy as np
from scipy.special import roots_legendre


@lru_cache(maxsize=None)
def quad(n):
    return roots_legendre(n)


def bump(x):
    # All requested nodes are interior Gauss nodes.
    t = 1/(1-x*x)
    f = np.exp(-t)
    g = -2*x*t*t
    return np.stack([f, f*g, f*(g*g-2*t*t-8*x*x*t**3)])


@lru_cache(maxsize=None)
def autocorrelation(n):
    """C, C'' and C'''' by integrating f f, -f' f', f'' f'' over the overlap."""
    x, w = quad(n)
    z, v = quad(2*n)
    delta = x+1
    half = 1-delta[:, None]/2
    u = half*z+delta[:, None]/2
    left = bump(u)
    right = bump(u-delta[:, None])
    norm = v@bump(z)[0]
    c = (left*right*half)@v/norm**2
    c[1] *= -1
    return delta, 2*w*c


def work(k, widths, d, order):
    delta, weights = autocorrelation(order)
    distances = np.array(widths)[:, None]*delta
    axis = [weights/(k*r)**np.array([0, 2, 4])[:, None] for r in widths]
    tr = np.trace(d)
    base = np.linalg.norm(d)**2-abs(tr)**2/2
    # Each tuple gives half the derivative order in each displacement coordinate.
    # Odd contributions vanish after symmetric integration of the sinc kernel.
    terms = {(0, 0, 0): base}
    for i in range(3):
        one = np.eye(3, dtype=int)[i]
        terms[tuple(one)] = 2*np.linalg.norm(d[:, i])**2-(tr.conjugate()*d[i, i]).real
        terms[tuple(2*one)] = .5*abs(d[i, i])**2
        for j in range(i):
            pair = one+np.eye(3, dtype=int)[j]
            terms[tuple(pair)] = (d[i, i].conjugate()*d[j, j]).real+2*abs(d[i, j])**2
    y2z2 = distances[1, :, None]**2+distances[2, None, :]**2
    total = 0
    for start in range(0, order, 12):
        stop = start+12
        r = np.sqrt(distances[0, start:stop, None, None]**2+y2z2)
        kernel = np.sinc(k*r/np.pi)
        for (m, n, p), coeff in terms.items():
            total += coeff*(axis[0][m, start:stop]@((kernel@axis[2][p])@axis[1][n]))
    return total


def radiation(k, widths, d, order):
    z, w = quad(order)
    phi = np.arange(2*order)*np.pi/order
    ns = []
    for cosine in z:
        r = np.sqrt(1-cosine*cosine)
        ns.append(np.stack([r*np.cos(phi), r*np.sin(phi), np.full_like(phi, cosine)], axis=1))
    directions = np.concatenate(ns)
    p = np.eye(3)-directions[:, :, None]*directions[:, None, :]
    tt = p@d@p-.5*np.trace(p@d, axis1=-2, axis2=-1)[:, None, None]*p
    x, v = quad(2*order)
    density = bump(x)[0]*v
    density /= density.sum()
    form = np.ones(len(directions))
    for r, n in zip(widths, directions.T):
        form *= np.cos(np.outer(k*r*n, x))@density
    intensity = np.sum(abs(tt)**2, axis=(1, 2))*form**2
    return .5*w@intensity.reshape(order, -1).mean(axis=1)


def compare(k, widths, d, null):
    print("k", k, "widths", widths, "null", null)
    for n in (64, 128):
        a = work(k, widths, d, n)
        b = radiation(k, widths, d, n//2)
        error = abs(a-b) if null else abs(a/b-1)
        print(n, "work %.13g flux %.13g error %.4g" % (a, b, error))
    assert error < 1e-8
    if null:
        assert abs(a) < 1e-8 and b < 1e-22
    else:
        assert a > 0 and b > 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=["primary", "reserve"])
    args = parser.parse_args()
    if args.group == "primary":
        for k in [1, 3]:
            compare(k, [1, 1, 1], np.diag([1., -1., 0.]), False)
    else:
        matrix = np.array([[.7j, .4j, .3], [.4j, 1, .2-.1j], [.3, .2-.1j, -.3]])
        for k in [2, 7]:
            compare(k, [1, .6, 1.5], matrix, False)
        for k in [1, 7]:
            compare(k, [1, 1, 1], np.eye(3), True)
