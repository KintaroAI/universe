"""Exact time recurrence for the axial 3-D lattice at half time steps.

The coefficient returned at index n is 4**n times the retarded kernel
at time n+1 for unit initial displacement at time 1. See ring_tail.md.
"""

from itertools import product
from math import prod, factorial

SIGNS = tuple(product((1, -1), repeat=3))
BITS = (1, 2, 4)
NULL = (0,)*8
DROP = [tuple(i ^ bit for bit in BITS if bit & i) for i in range(8)]
PLUS = (1, 1, 1)


def mix(v, d, signs=PLUS):
    """M1, M2 and M3 commute. Each square is a scalar matrix."""
    l, m, n = signs
    r, s, t = (a*b for a, b in zip(d, signs))
    a, b, c, e, f, g, h, j = v
    return (
        l*b+m*c+n*f, r*a+m*e+n*g, l*e+s*a+n*h, r*c+s*b+n*j,
        l*g+m*h+t*a, r*f+m*j+t*b, l*j+s*f+t*c, r*h+s*g+t*e,
    )


def factor(v, n, squared, shifts, audit=False):
    """Apply (n-M)^-1 using its commuting sign conjugates."""
    u = v
    for sign in SIGNS[1:]:
        other = mix(u, squared, sign)
        u = tuple(n*a-b for a, b in zip(u, other))
    den = prod(n-k for k in shifts)
    result = tuple(a//den for a in u)
    if audit:
        check = tuple(n*x-y for x, y in zip(result, mix(result, squared)))
        if check != v:
            raise ArithmeticError(("nonintegral solve", n, check, v))
    return result


def kernel(site, count, audit=True):
    r = tuple(map(abs, site))
    if len(r) != 3:
        raise ValueError("expected 3D")
    first = sum(r)
    if first >= count:
        yield from [0]*count
        return
    yield from [0]*first
    leading = factorial(first)//prod(factorial(a) for a in r)
    vector = tuple(leading*prod(x for bit, x in zip(BITS, r) if mask & bit)
                   for mask in range(8))
    yield vector[0]
    squared = tuple(a*a for a in r)
    shifts = tuple(sum(a*b for a, b in zip(sign, r)) for sign in SIGNS)
    # v[j] = coefficient at n-j-1. Retain six vectors only.
    v = [vector]+[NULL]*5
    mv = [mix(vector, squared)]+[NULL]*5
    for n in range(first+1, count):
        p, q, h, j, k, l = v
        u, w, x = mv[1::2]
        # Extract the RHS left after removing (nI-M) H_n.
        spill = [4*(n*(n-1)*a-16*(n-4)*(n-3)*b) for a, b in zip(q, j)]
        rhs = [n*(2*p[i]-16*q[i])
               +32*(n-2)*(q[i]-2*h[i]+16*j[i])
               -256*(n-4)*(j[i]-2*k[i]+16*l[i])
               -48*u[i]+768*w[i]-4096*x[i]
               +sum(spill[index] for index in DROP[i])
               for i in range(8)]
        updated = factor(tuple(rhs), n, squared, shifts, audit)
        v = [updated]+v[:-1]
        mv = [mix(updated, squared)]+mv[:-1]
        yield updated[0]


def samples(site, count):
    return [a/(1 << (2*n)) for n, a in enumerate(kernel(site, count))]


if __name__ == "__main__":
    for x in [(0, 0, 0), (1, 0, 0), (0, 1, 3)]:
        print(x, list(kernel(x, 12)))
