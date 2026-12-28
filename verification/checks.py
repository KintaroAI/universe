"""Independent checks using exact arithmetic, including controls that must fail."""
from sympy import Rational, diff, expand, pi, simplify, symbols
from sympy.physics.units import length, time
from sympy.physics.units.systems.si import dimsys_SI
import z3


def require(condition, name):
    if not condition:
        raise ValueError(name)


def solver_checks():
    """A refutation is useful only if the hypotheses are consistent."""
    def check(name, hypotheses, question, expected=z3.unsat):
        solver = z3.Solver()
        solver.set(timeout=10000)
        solver.add(*hypotheses)
        require(solver.check() == z3.sat, f"{name} has inconsistent or unresolved premises")
        solver.add(question)
        answer = solver.check()
        require(answer == expected, f"{name} returned {answer}, expected {expected}")
        print(f"  {name} [{answer}]")

    p, r = z3.Reals("p r")
    drift = p-(1-p)*r
    probability = [p >= 0, p <= 1, r >= 0, r <= 1]
    bounded = probability + [3*r <= 2]
    check("L-019 lower bound violation", bounded, 3*drift < 5*p-2)
    check("L-019 fair coin counterexample", bounded + [2*p == 1], 6*drift < 1)
    check("Equality at the prism fraction", bounded + [2*p == 1, 3*r == 2],
          6*drift == 1, z3.sat)
    check("Two sites violate the bound without the size condition",
          probability + [2*p == 1, r == 1], 6*drift < 1, z3.sat)
    # Per accepted event the denominator is the probability of acceptance.
    # At the sharp configuration the normalized result is 1/5.
    accepted = p + (1-p)*r
    check("Changing the denominator changes the value",
          bounded + [2*p == 1, 3*r == 2], 5*drift == accepted, z3.sat)
    a, b, c = z3.Ints("ab ac bc")
    count = z3.Sum([z3.If(d == 1, 1, 0) for d in (a+b, a+c, b+c)])
    check("All three neighbors qualify",
          [z3.Or(i == 0, i == 1) for i in (a, b, c)], count == 3)
    u, v = z3.Reals("splitExposure mergeExposure")
    exposure = [2*p > 1, p <= 1, u >= 0, u <= 1, v >= 0, v <= 1]
    source = p*u - (1-p)*v
    check("L-010 negative source with the same sampler", exposure + [u == v], source < 0)
    check("Different samplers can permit a sink", exposure, source < 0, z3.sat)


def symbolic_checks():
    p, r, u = symbols("p r u", real=True)
    drift = p-(1-p)*r
    require(expand(drift.subs(r, 1)-(2*p-1)) == 0, "L-001 successful gain")
    require(expand(3*drift-(5*p-2)-(1-p)*(2-3*r)) == 0, "L-019 slack factorization")
    require(drift.subs({p: Rational(1, 2), r: Rational(2, 3)}) == Rational(1, 6),
            "L-019 equality")
    require(expand(p*u-(1-p)*u-(2*p-1)*u) == 0, "L-010 common sampler")
    # L-008 checks normalization of the proposed limiting frequencies only.
    k = symbols("k", integer=True, positive=True)
    freq = 1440/(k*(k+1)*(k+2)*(k+3)*(k+4))
    tail = 360/(k*(k+1)*(k+2)*(k+3))
    require(simplify(freq-tail+tail.subs(k, k+1)) == 0 and tail.subs(k, 3) == 1,
            "L-008 telescoping degree frequencies")
    print("  SymPy checked L-001, L-008 normalization, L-010 and L-019")


def dimensional_checks():
    """Check the benchmark in docs/derivations.md using physical length and time."""
    radius, flow = symbols("radius flow", positive=True)
    speed = flow/(4*pi*radius**2)
    acceleration = speed*diff(speed, radius)
    require(simplify(acceleration + 2*(flow/(4*pi))**2/radius**5) == 0,
            "constant-volume tracer derivative")
    # Substitute the same symbols with their dimensions. Constants such
    # as pi and numerical coefficients are dimensionless.
    def dimension(expr):
        return expr.subs({flow: length**3/time, radius: length, pi: 1}).as_coeff_Mul()[1]

    equivalent = dimsys_SI.equivalent_dims
    require(equivalent(dimension(speed), length/time), "volume flux to speed")
    require(equivalent(dimension(acceleration), length/time**2), "tracer acceleration")
    require(not equivalent(dimension(flow**2/radius**2), length/time**2),
            "incorrect exponent should fail with fixed volume flux")
    print("  SymPy checked the constant-flow derivative, dimensions and a wrong-power control")


if __name__ == "__main__":
    solver_checks()
    symbolic_checks()
    dimensional_checks()
