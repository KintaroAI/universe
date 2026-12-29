"""Dimensionless steady advection tests, using solid angle 1 and site volume 1."""

import argparse
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import exp, expm1, isclose, pi, sqrt


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def near(a, b):
    need(isclose(a, b, abs_tol=1e-13, rel_tol=1e-10), (a, b))


def ratio_bound(h, q0, q1, q2):
    """Return slack in the bound on adjacent drops in squared speed."""
    a, b, c = q0, q1 / h**2, q2 / h**4
    return (h**2 + 1) * (a*a - b*b) - h**4 * (b*b - c*c)


def sharp_k(h, r):
    """Independently differentiate the proposed squared flux on [1,h]."""
    t = 2*h/3
    if r <= t:
        q2, dq2 = t*r**2, 2*t*r
    else:
        q2, dq2 = 2*r**3 - r**4/t, 6*r**2 - 4*r**3/t
        # Sign of d^2 q / dr^2, where q is positive on the interval.
        ddq2 = 12*r - 12*r**2/t
        need(2*q2*ddq2 <= dq2*dq2, "flux not concave")
    need(0 <= r*dq2 <= 2*q2, "shape")
    if r == h:
        need(dq2 == 0, "outer derivative")
    return 2*q2/r**3 - dq2/(2*r**2)


def extremizer(h):
    steps = 384
    k = [sharp_k(h, 1 + (h-1)*i/steps) for i in range(steps+1)]
    need(min(k) == 1 and max(k) == max(1, 2*h/3), "sharp spread")
    if 2*h >= 3:
        t = 2*h/3
        need(sharp_k(h, t) == 1, "join")
        need(2*t**3 - t**4/t == t**3, "join value")
        need(6*t**2 - 4*t**3/t == 2*t*t, "join slope")
    return (max(k)-min(k))/(max(k)+min(k))


def piecewise(h):
    tried = tight = 0
    for c, b, a in combinations_with_replacement([F(i, 4) for i in range(9)], 3):
        for core in (F(0), F(1, 3), F(2)):
            first = core + a
            if not first:
                continue
            second = first + b*(h-1)
            third = second + c*(h*h-h)
            slack = ratio_bound(h, first, second, third)
            need(slack >= 0, (h, a, b, c, core, slack))
            need((not slack) == (core == 0 and a == b and c == 0), "tight")
            tried += 1
            tight += not slack
    need(tried == 494 and tight == 8, (tried, tight))
    # One unit of negative core credit, scaled to keep inward acceleration at 1.
    credit = F(49, 100)
    need(ratio_bound(h, 1-credit, h-credit, h*h-credit) < 0, "launch example")
    return tried, tight


def pair(profile, r):
    """Flux, derivative. Mixture and exponential have equal total budgets."""
    if profile == "compact":
        return 1.0, 0.0  # outside
    if profile == "persistent":
        return r, 1.0
    if profile == "exponential":
        return -expm1(-r), exp(-r)
    if profile == "mixture":
        return (-expm1(-4*r)-expm1(-r/4))/2, (4*exp(-4*r)+exp(-r/4)/4)/2
    raise ValueError(profile)


def ordinary(h, mult):
    for profile in ("compact", "persistent", "exponential", "mixture"):
        qx = [pair(profile, r)[0] for r in (1, h, h*h)]
        need(ratio_bound(h, *qx) >= -1e-13, "drops")
        values = []
        for i in range(65):
            r = h**(i/64)
            q, dq = pair(profile, r)
            need(0 <= r*dq <= q + 1e-14, profile)
            u = q/r**2
            k = q*(2*q-r*dq)/r**3
            for m in mult:
                du = (m*dq-2*m*q/r)/r**2
                near(-r*r*(m*u)*du, m*m*k)
            values.append(k)
        need(max(values)/min(values) + 1e-12 >= 2*h/3, "spread")
        if profile == "compact":
            near(values[0]/values[-1], h**3)
        if profile == "persistent":
            near(values[0]/values[-1], h)


def outside(h):
    # Delayed peak with terminal radius >h*h. CDF=(r/R)^(3/2) on [0,R].
    end = 2*h*h
    qs = [(r/end)**1.5 for r in (1, h, h*h)]
    need(ratio_bound(h, *qs) < 0, "delayed control")
    for r, q in zip((1, h, h*h), qs):
        dq = 1.5*q/r
        near(q*(2*q-r*dq)/r**3, 0.5/end**3)
        # Separate control. Constant number flux, variable number density.
        n, dn = r**(-1.5), -1.5*r**(-2.5)
        u = 1/(r*r*n)
        du = -u*(2/r + dn/n)
        near(-r*r*u*du, 0.5)


def si_comparison():
    # NIST 2022 CODATA, central values. Input only for scale.
    newton = 6.67430e-11
    proton = 1.67262192595e-27
    u = sqrt(2*newton*proton)
    print(f"one metre, m/s {u:.8g}, cubic metres/s {4*pi*u:.8g}")


def main(group):
    small = group == "small"
    ratios = (2, 4, 8) if small else (16, F(3, 2), F(5, 3), F(7, 2))
    all_cases = all_tight = 0
    for h in map(F, ratios):
        ordinary(float(h), (2, 4) if small else (3, 7, 16))
        err = extremizer(h)
        if small:
            need(ratio_bound(h, 1, h, h) == 0, "sharp case")
        else:
            n, tight = piecewise(h)
            all_cases += n
            all_tight += tight
            outside(float(h))
        print("ratio", h, "minimum error", err, "drop bound", (h*h+1)/h**4)
    if not small:
        print("profiles", all_cases, "tight", all_tight)
        si_comparison()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=("small", "reserve"))
    main(parser.parse_args().group)
