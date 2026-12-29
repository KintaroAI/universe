"""Quadratic action, angular mean and compact binary source checks."""

import sympy as sp


def action():
    eta = sp.diag(-1, 1, 1, 1)
    k = sp.Matrix(sp.symbols("t x y z"))
    u = sp.Matrix(sp.symbols("a b c d"))
    h = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"h{min(i,j)}{max(i,j)}"))

    def contract(x, y):
        return sp.trace(x*eta*y*eta)

    def kinetic(x):
        raised = eta*k
        trace = sp.trace(eta*x)
        div = (x-eta*trace/2)*raised
        return (-k.dot(raised)*(contract(x, x)-trace**2/2)+2*div.dot(eta*div))

    assert sp.expand(kinetic(h+k*u.T+u*k.T)-kinetic(h)) == 0
    # Test interaction gauge invariance on a general conserved null amplitude.
    stress = h[1:, 1:]
    j = stress[:, 2]
    t = sp.Matrix.vstack(sp.Matrix([[j[2], *j]]), j.row_join(stress))
    k0 = sp.Matrix([1, 0, 0, -1])
    pure = k0*u.T+u*k0.T
    assert sp.expand(sp.trace(t*pure)) == 0
    assert sp.expand(pure[0, 1]) != 0
    print("quadratic and conserved coupling gauge checks passed")


def mean():
    # Rotation diagonalizes any real symmetric matrix. Average the TT norm.
    x, y, z = sp.symbols("x y z")
    eigen = [x, y, z]
    full = x*x+y*y+z*z
    trace = x+y+z
    mean_a = trace/3
    mean_aa = ((trace**2+2*full)/15)
    mean_b = full/3
    result = full-2*mean_b+mean_aa-(trace**2-2*trace*mean_a+mean_aa)/2
    assert sp.expand(result-2*(full-trace**2/3)/5) == 0


def binary():
    # Separate power inputs of kinetic momentum flux and binding stress.
    t, f, x = sp.symbols("t f x", real=True)
    r = sp.Matrix([sp.cos(t), sp.sin(t), 0])
    v = r.diff(t)
    a = v.diff(t)
    matter = v*v.T
    binding = a*r.T
    moment = r*r.T
    assert sp.simplify(moment.diff(t, 2)/2-matter-binding) == sp.zeros(3, 3)
    assert sp.simplify(moment.diff(t, 3)-4*matter.diff(t)) == sp.zeros(3, 3)
    # Distributional divergence in a test function restricted to a straight link.
    test = sp.Function("test")
    result = sp.integrate(-f*sp.diff(test(x), x), (x, 0, 1))
    assert sp.expand(result-f*(test(0)-test(1))) == 0
    print("quadrupole and binding checks passed")


if __name__ == "__main__":
    action()
    mean()
    binary()
