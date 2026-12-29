"""U-004b.01. Nominal relative charges. Inputs and sources in composition.md."""
from fractions import Fraction as F
import z3


def require(test, context):
    if not test:
        raise AssertionError(context)


def atom(z, b, ar):
    return F(z) / F(ar), (F(b)-F(z)) / F(ar)


def mix(*ingredients):
    require(sum(frac for frac, _ in ingredients) == 100, ingredients)
    return tuple(sum(frac * species[i] for frac, species in ingredients) / 100
                 for i in range(2))


# Columns Z, B (mean count), A_r as printed. Retain the precision of each source.
pt = atom(78, "195.120", "195.084")
rh = atom(45, 103, "102.9055")
ti = atom(22, "47.9183", "47.867")
al = atom(13, 27, "26.9815")
v = atom(23, "50.9975", "50.9415")
be = atom(4, 9, "9.0121831")
fe_z = F(26)/F("55.845")
s1 = mix((90, ti), (6, al), (4, v))
s2 = mix((90, pt), (10, rh))
pairs = ((s1, s2), (be, ti))


def charge(x, a):
    return a*x[0] + (1-a)*x[1]


def ratio(x, y):
    return 2*(x-y)/(x+y)


def eta(pair, a):
    return ratio(*(charge(x, a) for x in pair))


def feasible(comparisons, limit, delta):
    """Relax the uncertain ratios to necessary *linear* constraints."""
    q = lambda f: z3.RealVal(str(f))
    a = z3.Real("proton_weight")
    solver = z3.SolverFor("QF_LRA")
    solver.add(a >= 0, a <= 1)
    for x, y in comparisons:
        require(min(x+y) > delta, "positive denominator")
        u, w = [a*q(z)+(1-a)*q(n) for z, n in (x, y)]
        allowed = q(limit)*((u+w)/2+q(delta)) + 2*q(delta)
        solver.add(u-w <= allowed, w-u <= allowed)
    result = solver.check()
    require(result != z3.unknown, "solver did not decide")
    if result == z3.sat:
        return solver.model().eval(a).as_fraction()
    return None


def main():
    for name, values, ref in [
            ("PtRh", s2, (40357, 59668, 100026)),
            ("TiAlV", s1, (46061, 54043, 100105))]:
        row = (*values, sum(values))
        print(name, *(f"{float(x):.9f}" for x in row))
        require(all(abs(100000*x-y) <= 1 for x, y in zip(row, ref)), (name, row, ref))

    dz, dn = [x-y for x, y in zip(s1, s2)]
    a0 = -dn/(dz-dn)
    require(0 <= a0 <= 1 and eta(pairs[0], a0) == 0, "normalization")
    print(f"equalizing a {float(a0):.12f} ratio a/b {float(a0/(1-a0)):.12f}")
    for name, a in (("proton", F(1)), ("nucleon", F(1, 2)), ("tuned", a0)):
        print(name, *(f"{float(eta(p, a)):+.11f}" for p in pairs))
    require(eta(pairs[0], F(1)) > F(1, 10), "proton forecast")
    require(F("0.0005") < eta(pairs[0], F(1, 2)) < F("0.002"), "nucleon forecast")
    require(ratio(F(1), F(1)) == 0, "universal")
    for pair in pairs:
        a = feasible([pair], 0, 0)
        require(a is not None and eta(pair, a) == 0, "positive control")
    for delta in (0, F("0.0001")):
        require(feasible(pairs, F("0.001"), delta) is None, "exclusion")
    print("single pairs feasible 2 combined infeasible 2")

    # Also bound the optimum nominal minimax contrast with a verified upper witness.
    lo, hi = F(0), F(1, 100)
    for _ in range(40):
        mid = (lo+hi)/2
        if feasible(pairs, mid, 0) is None:
            lo = mid
        else:
            hi = mid
    a = feasible(pairs, hi, 0)
    require(max(abs(eta(p, a)) for p in pairs) <= hi, "witness")
    print(f"best nominal {float(lo):.15f} to {float(hi):.15f}, a {float(a):.12f}")
    diff = al[0]/fe_z-1
    require(F("0.01") < abs(diff) < F("0.1"), "active mismatch")
    print(f"active Al vs Fe {float(diff):+.10f}")
    md, ma = F("3.3435837768"), F("6.6446573450")  # in 10^-27 kg
    require(2*md != ma, "equal counts")
    print(f"equal counts rate contrast He4 vs two D {float(ratio(2*md, ma)):.10f}")


if __name__ == "__main__":
    main()
