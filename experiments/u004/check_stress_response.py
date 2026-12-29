"""Local response coefficients from conserved sources and observable wave tides."""

import sys

import sympy as sp


Q = sp.Rational
A, B, C, D, E = PARAM = sp.symbols("A B C D E")
RATE = sp.symbols("d", positive=True)
STRESS = sp.symbols("xx xy xz yy yz zz")
XX, XY, XZ, YY, YZ, ZZ = STRESS
P = sp.Matrix([[XX, XY, XZ], [XY, YY, YZ], [XZ, YZ, ZZ]])
ETA = sp.diag(-1, 1, 1, 1)


def solution(d):
    s = d**2
    return dict(zip(PARAM, [s, 2*s, s, -s**2, 2*s**2]))


def matrices(d, normal, stress):
    # T has contravariant components, h covariant. Suppress the 2 G Green kernel.
    current = d*stress*normal
    energy = d*normal.dot(current)
    coord = sp.Matrix([1, *(-d*normal)])
    source = sp.Matrix.vstack(sp.Matrix([[energy, *current]]), current.row_join(stress))
    assert source*coord == sp.zeros(4, 1)
    trace = sp.trace(stress)
    space = (C*energy+D*trace)*sp.eye(3)+E*stress
    metric = sp.Matrix.vstack(sp.Matrix([[energy+A*trace, *(-B*current)]]),
                              (-B*current).row_join(space))
    # Coefficients of -2 times R_0i0j for a common phase derivative.
    tidal = sp.Matrix(3, 3, lambda i, j: (
        metric[i+1, j+1]+metric[0, 0]*coord[i+1]*coord[j+1]
        -metric[0, j+1]*coord[i+1]-metric[i+1, 0]*coord[j+1]))
    return source, metric, tidal.expand()


def algebra():
    n = sp.Matrix([0, 0, 1])
    d = RATE
    _, _, k = matrices(d, n, P)

    def equations(exprs):
        return [sp.expand(z).coeff(y) for z in exprs for y in STRESS if sp.expand(z).coeff(y) != 0]

    transverse = equations(k*n)
    trace = equations([sp.trace(k)])
    system = sp.Matrix(transverse+trace)
    assert len(sp.solve(list(system), PARAM, dict=True)) == 1
    assert sp.solve(list(system), PARAM, dict=True)[0] == solution(d)
    assert sp.Matrix(transverse).jacobian(PARAM).rank() == 3
    assert sp.Matrix(trace).jacobian(PARAM).rank() == 2
    assert system.jacobian(PARAM).rank() == 5
    assert sp.solve([v.subs(d, 1) for v in transverse]+[A-C, A-1],
                    PARAM, dict=True) == [solution(sp.Integer(1))]
    for control in [[1, 0, 1, 1, 0], [1, 2, 1, 1, 0], [0, 0, 0, 0, 0]]:
        reject = system.subs(dict(zip(PARAM, control))).subs(d, 1)
        assert any(v != 0 for v in reject)
    print("constraint ranks 3 2 5, unique response", solution(d))


def reserve():
    stresses = [P.subs(dict(zip(STRESS, (Q((r+2)*(i+1) % 11 - 5, 3+i)
                                          for i in range(6))))) for r in range(1, 8)]
    normals = [sp.Matrix([Q(2, 3), -Q(1, 3), Q(2, 3)]),
               sp.Matrix([Q(3, 13), Q(4, 13), -Q(12, 13)]),
               sp.Matrix([-Q(4, 5), 0, Q(3, 5)])]
    tests = 0
    for d in [Q(1, 1), Q(2, 3), Q(7, 4)]:
        for n in normals:
            assert n.dot(n) == 1
            plane = sp.eye(3)-n*n.T
            for stress in stresses+[n*n.T, plane]:
                source, h, k = matrices(d, n, stress)
                result = k.subs(solution(d))
                assert result*n == sp.zeros(3, 1) and sp.trace(result) == 0
                tf = plane*stress*plane-plane*sp.trace(plane*stress)/2
                assert result == 2*d**4*tf
                if stress in (n*n.T, plane):
                    assert result == sp.zeros(3, 3)
                if d == 1:
                    h = h.subs(solution(d))
                    reverse = h-ETA*sp.trace(ETA*h)/2
                    assert reverse == 2*ETA*source*ETA
                    wave = sp.Matrix([-1, *(-n)])
                    assert reverse*wave == sp.zeros(4, 1)
                tests += 1
    print("conservation and tilted wave tests", tests)


if __name__ == "__main__":
    algebra()
    if sys.argv[1:] == ["reserve"]:
        reserve()
    elif sys.argv[1:] != ["primary"]:
        raise SystemExit("choose primary or reserve")
