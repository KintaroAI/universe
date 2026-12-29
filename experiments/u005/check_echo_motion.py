"""U-005c.02. Measure echo balance by intersections, then compare to clock predictions."""
import argparse
import math

import sympy as sp


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def dot(a, b):
    return math.fsum(x*y for x, y in zip(a, b))


def flight(d, v, speed):
    # Find the first positive zero of |d + v*t| - speed*t by bracketing.
    # No clock or length law enters the event solver.
    length = math.hypot(*d)
    hi = length/(speed-math.hypot(*v))*1.01
    lo = 0.
    for _ in range(57):
        u = (lo+hi)/2
        if math.hypot(*(x+w*u for x, w in zip(d, v))) > speed*u:
            lo = u
        else:
            hi = u
    return hi


def align(beta, transverse):
    v = (beta, 0., 0.)
    across = 2*flight((0., transverse, 0.), v, 1.)
    along = flight((1., 0., 0.), v, 1.)+flight((-1., 0., 0.), v, 1.)
    return across/along


def trace(points, axis, beta, length, transverse, a, b, pause=0.):
    speed = a/b
    v = [beta*speed*x for x in axis]
    t, rest = 0., 0.
    for start, end in zip(points, points[1:]):
        d = [y-x for x, y in zip(start, end)]
        rest += math.hypot(*d)
        parallel = (length-transverse)*dot(axis, d)
        loc = [(transverse*x + parallel*w)/b for x, w in zip(d, axis)]
        t += flight(loc, v, speed)+pause
    return t, rest


def events(extra):
    origin = (0., 0., 0.)
    x, y, z = (1., 0., 0.), (0., 1., 0.), (0., 0., 1.)
    paths = [(origin, x, origin), (origin, y, origin), (origin, x, y, z, origin)]
    axes = [x]
    speeds = (0., .338, -.338)
    patches = [(1., 1.)]
    if extra:
        paths += [(z, (3., 4., 0.), y, (2., 1., -1.), z),
                  (origin, x, y, x, z, (1., 1., 3.), origin)]
        axes += [(2/3, -1/3, 2/3)]
        speeds += (.5, -.5, .9, -.9)
        patches += [(.875, 8/7), (.625, 1.6)]
    errors = []
    for beta in speeds:
        length = align(beta, 1.)
        forecast = math.sqrt(1-beta*beta)
        require(abs(length-forecast) < 1e-11, "length")
        for axis in axes:
            for path in paths:
                for a, b in patches:
                    for route in (path, path[::-1]):
                        t, rest = trace(route, axis, beta, length, 1., a, b)
                        errors.append(abs(rest/(t*a*forecast)-1))
    require(max(errors) < 1e-10, "closed")
    beta = .6
    # Rigid equal coordinate arms fail. Nonreciprocal rescaling preserves
    # the directional agreement but changes the overall clock rate.
    for length, transverse, ok in ((1., 1., False), (align(beta, 2.), 2., True)):
        t, s = [trace(path, x, beta, length, transverse, 1., 1.)[0] for path in paths[:2]]
        require((abs(t-s) < 1e-10) == ok and abs(t-2.5) > .1, "broken controls")
    a = align(beta, 1.)
    fwd = trace((origin, x), x, beta, a, 1., 1., 1.)[0]
    rev = trace((x, origin), x, beta, a, 1., 1., 1.)[0]
    require(abs(fwd-rev) > .5 and abs(fwd+rev-2.5) < 1e-12, "open")
    moving = trace(paths[0], x, beta, a, 1., 1., 1., .1)[0]
    still = trace(paths[0], x, 0, 1., 1., 1., 1., .1)[0]
    require(abs(still/moving-.8) > .01, "coordinate dead time")
    print("closed paths", len(errors), "max error", max(errors))
    print("open legs", fwd, rev, "delayed rate", still/moving)


def phase_action():
    v, c, m, a, b = sp.symbols("v c m a b", positive=True)
    L = -m*c**2*a*sp.sqrt(1-b**2*v**2/(a**2*c**2))
    p = sp.diff(L, v)
    E = v*p-L
    require(sp.simplify((E/a)**2-(p*c/b)**2-m**2*c**4) == 0, "mass shell")
    require(sp.simplify(sp.diff(p, v).subs(v, 0) - m*b*b/a) == 0, "inertia")
    v0 = .338
    target = math.sqrt(1-v0**2)
    print("ion clock rate", target, "quadratic fractional miss", target/(1-v0*v0/2)-1)
    # Test an alternative velocity law in the same units.
    trial = -m*c*c*(1-v*v/(2*c*c))
    pt = sp.diff(trial, v)
    require(sp.simplify((v*pt-trial)**2-c*c*pt**2-m*m*c**4) != 0, "negative control")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    extra = parser.parse_args().mode == "reserve"
    events(extra)
    phase_action()
