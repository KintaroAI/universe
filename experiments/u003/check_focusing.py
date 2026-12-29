"""Coordinate balance, cloud release and ten observer projections."""

import itertools
import sys

import sympy as sp


ETA = sp.diag(-1, 1, 1, 1)


def density_and_current(h, k):
    # Symbol of differentiation. Units kappa=c=1.
    return -k[0]*h[1:, 1:].trace()/2, k[1:, :]*h[0, 0]/2-k[0]*h[1:, 0]


def weak():
    h = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"h{min(i,j)}{max(i,j)}"))
    k = sp.Matrix(sp.symbols("w x y z"))
    u = sp.Matrix(sp.symbols("a b c d"))
    ricci = ((h*ETA*k)*k.T+k*(h*ETA*k).T
             -k.dot(ETA*k)*h-(ETA*h).trace()*k*k.T)/2
    d, j = density_and_current(h, k)
    assert sp.expand(k[0]*d-k[1:, :].dot(j)-ricci[0, 0]) == 0
    pure = -(k*u.T+u*k.T)
    d0, j0 = density_and_current(pure, k)
    assert (j0-k[0]**2*u[1:, :]).expand() == sp.zeros(3, 1)
    assert sp.expand(k[0]*d0-k[1:, :].dot(j0)) == 0
    # Static potential, then a pure TT perturbation moving in the third direction.
    assert density_and_current(2*sp.eye(4), k.subs(k[0], 0))[1] == k[1:, :]
    wave = sp.Matrix([1, 0, 0, -1])
    tt = sp.diag(0, 1, -1, 0)
    assert density_and_current(tt, wave) == (0, sp.zeros(3, 1))
    # Second derivative of the normalized determinant at the initial instant.
    p, q = sp.symbols("p q")
    rate = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"v{i}{j}"))
    acc = sp.diag(p, q, 0)
    t = sp.Symbol("t")
    volume = (sp.eye(3)+t*rate+t*t*acc/2).det()
    assert sp.expand(2*volume.coeff(t, 2)-acc.trace()-rate.trace()**2+(rate**2).trace()) == 0
    print("linearized curvature and determinant tests passed")


def observers():
    columns = [sp.Matrix([1, 0, 0, 0])]
    for i in range(1, 4):
        for sign in [-1, 1]:
            v = sp.Matrix([5, 0, 0, 0])
            v[i] = sign*3
            columns.append(v/4)
    for i, j in itertools.combinations(range(1, 4), 2):
        v = sp.Matrix([11, 0, 0, 0])
        v[i] = v[j] = 6
        columns.append(v/7)
    assert all(v.dot(ETA*v) == -1 for v in columns)
    return columns


def design(v):
    return [v[i]*v[j]*(1 if i == j else 2)
            for i, j in itertools.combinations_with_replacement(range(4), 2)]


def extra():
    columns = observers()
    matrix = sp.Matrix([design(v) for v in columns])
    assert matrix.rank() == 10 and matrix[:7, :].rank() == 7
    # Loss of any row has an exact undetectable direction.
    for i in range(10):
        block = matrix.copy()
        block.row_del(i)
        kernel, = block.nullspace()
        assert (matrix*kernel)[i] != 0
    print("ten observers determinant", matrix.det())
    # Axis average erases signs and every off-diagonal response.
    average = sum((matrix[i, :] for i in range(1, 7)), sp.zeros(1, 10))/6
    assert average == sp.Matrix([[25, 0, 0, 0, 3, 0, 0, 3, 0, 3]])/16
    sources = [sp.diag(1, 0, 0, 0), sp.diag(1, -1, -1, -1),
               sp.diag(3, 1, 1, 1), sp.diag(2, -1, 1, 0),
               sp.Matrix([[2, 1, 0, 0], [1, 2, 0, 0], [0, 0, 1, -1], [0, 0, -1, 1]])]
    for tensor in sources:
        form = 2*tensor-ETA*(ETA*tensor).trace()
        samples = sp.Matrix([u.dot(form*u) for u in columns])
        coeff = matrix.inv()*samples
        for i in range(1, 8):
            v = sp.Matrix([sp.Rational(i, 28), -sp.Rational(i+2, 26), sp.Rational(1, 7)])
            data = sp.Matrix([1+v.dot(v), *(2*v)])/(1-v.dot(v))
            assert data.dot(ETA*data) == -1
            assert sp.Matrix(design(data)).dot(coeff) == data.dot(form*data)
        print("sample", list(samples[:3, 0]), "range", min(samples), max(samples))
    print("observer reconstructions", len(sources)*7)


if __name__ == "__main__":
    weak()
    if sys.argv[1:] == ["reserve"]:
        extra()
    elif sys.argv[1:] != ["primary"]:
        raise SystemExit("choose primary or reserve")
