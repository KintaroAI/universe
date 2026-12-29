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

    degree, erased = z3.Ints("degree erased")
    local = [degree >= 1, 0 <= erased, erased <= 2,
             z3.Or(degree == 2, degree == 3, erased == 0)]
    births = z3.If(degree == 1, 1, degree*(degree-1))
    check("L-033 local cost violation", local, births+56 < 10*erased+14*degree)
    check("Dropping the degree restriction fails", local[:-1],
          births+56 < 10*erased+14*degree, z3.sat)
    real = z3.Real("fractional_degree")
    check("Rounding degree before L-033 matters", [real >= 4],
          real*(real-1)+56 < 14*real, z3.sat)
    # Check the local charge equations before and after a leaf action.
    f1, f2, f3, alpha, beta = z3.Reals("f1 f2 f3 triangle bridge")
    equations = [f3+f2-f1+alpha-beta == 0, 2*f3-f2+alpha-beta == 0,
                 2*f3-f2+alpha == 0, f3+f2-f1-beta == 0]
    check("L-039 nonzero triangle or bridge term", equations,
          z3.Or(alpha != 0, beta != 0))
    check("L-039 nonzero interior solution", equations, f3 != 0, z3.sat)
    check("L-039 nonzero solution with a fallback", equations+[f2 == 0], f3 != 0)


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
    # Before the loss boundary, the change in the role potential is
    # (2a/k-b)*U(k). At the extremal rates it vanishes.
    j = symbols("j", integer=True, positive=True)
    fresh, loss = symbols("fresh loss", nonnegative=True)
    potential = 2/((j+1)*(j+2))
    delta = fresh*potential.subs(j, j-1)-(fresh+loss)*potential
    require(simplify(delta-(2*fresh/j-loss)*potential) == 0, "L-035 conditional drift")
    n, m, boundary = symbols("n m boundary", integer=True, positive=True)
    charge = 4*n-2*m
    require(expand(charge.subs({n: n+1, m: m+2})-charge) == 0, "L-038 ordinary")
    require(expand(charge.subs({n: n+1, m: m+1})-charge) == 2, "L-038 fallback")
    require(expand((charge-boundary).subs({m: n, boundary: 1})) == 2*n-1,
            "L-041 cycle attached by one bridge")
    print("  SymPy checked L-001, L-008 normalization, L-010, L-019, L-035, L-038 and L-041")


def radial_checks():
    from sympy import Function
    r, t = symbols("r t", positive=True)
    q = Function("q")(r)
    u = q/r**2
    k = -r**2*u*diff(u, r)
    require(simplify(k-q*(2*q-r*diff(q, r))/r**3) == 0, "L-111 scaling")
    # Extremizer on either side of its join. Compute k from squared flux.
    inner, outer = t*r**2, r**3*(2-r/t)
    for q2, target in ((inner, t/r), (outer, 1)):
        require(simplify(-r**2*diff(q2/r**4, r)/2-target) == 0, "L-111 shape")
    for order in (0, 1):
        require(diff(inner-outer, r, order).subs(r, t) == 0, "L-111 join")
    # On t <= r <= 3t/2, second derivative of q is nonpositive
    # since 2*outer*outer'' - outer'^2 is nonpositive.
    require(expand(diff(outer, r) - 2*r**2*(3*t-2*r)/t) == 0, "L-111 slope")
    require(expand(diff(outer, r, 2) + 12*r*(r-t)/t) == 0, "L-111 concavity")
    print("  SymPy checked the L-111 derivative, sharp profile and join")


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
    radial_checks()
    dimensional_checks()
