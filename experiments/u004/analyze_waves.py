"""Test only the recorded sensor outputs. Predictions in waves.md."""

import argparse
import gc
import math
from pathlib import Path

import numpy as np

from lattice_reference import Reference
from run_waves import GROUPS, OFFSETS, PAIRS, PROBES, PULSE, STATIC, box, load, positions
from run_waves import sources
from wave_cases import Q, add, cloud, links, require

AREA = 4*math.pi
norm = np.linalg.norm


class Scores:
    def __init__(self):
        self.results = []

    def expect(self, test, label, *details):
        self.results.append((bool(test), label))
        print("OK" if test else "MISS", label,
              *(format(x, ".7g") if isinstance(x, (float, np.floating)) else x
                for x in details))

    def summary(self):
        bad = [label for ok, label in self.results if not ok]
        print("decisions", len(self.results), "misses", len(bad), bad)


def static(root, key, scores, k0=None):
    g = GROUPS[key]
    results = {}
    for s, kind in STATIC:
        field = {}
        r, data = load(root, f"{key}-{s}-{kind}")
        for radius, v in positions(g):
            x = add(g.center, v)
            phi = Q*g.strength/(AREA*radius)
            a = phi/radius
            now, prev = r.steps, r.steps-4
            j = np.array(r.current(data, now, x))/a
            delta = (data[now, x]-data[prev, x])/phi
            delta_j = j-np.array(r.current(data, prev, x))/a
            unit = np.array(v)/radius
            inward = -j@unit
            field[v] = dict(p=data[now, x]/phi, j=j, change=max(abs(delta), norm(delta_j)),
                            radial=inward-1, transverse=norm(j+inward*unit), u=unit,
                            r=radius, steady=data[now, x])
        require(len(field) == (138 if key == "A" else 174), "static coverage")
        results[s, kind] = field
    if k0 is None:
        require(key == "A", "calibration")
        k0 = 1+results[19, "walk"][24, 0, 0]["radial"]
        print("calibrated mu per unit of strength", k0*Q/AREA,
              "ratio to continuum", format(k0, ".12g"))
    for s in (7, 19):
        ref = Reference(s, 144)
        point = results[s, "point"]
        matched = results[s, "walk"]
        errors, signs = [], []
        for d in ((16, 32, 64) if key == "A" else (16, 32, 64, 128)):
            ep, ej = map(float, ref.errors((d, 0, 0)))
            for f in point.values():
                if f["r"] != d:
                    continue
                errors.extend((abs(f["p"]-1-ep), norm(f["j"]+(1+ej)*f["u"])))
                if d in (16, 32):
                    signs.append(f["radial"]*ej > 0)
        require(len(signs) == 12, "sign coverage")
        change = max(f["change"] for f in point.values())
        scores.expect(max(errors) < 5e-6 and all(signs) and change < 5e-6,
                      f"{key}{s}-settled", max(errors), int(all(signs)), change)
        for d in (16, 32, 64):
            v = point[d, 0, 0]
            print("  axial fractional error", d, "%.8g" % v["radial"])
        diff = max(max(abs(f["p"]-point[v]["p"]), norm(f["j"]-point[v]["j"]))
                   for v, f in matched.items())
        scores.expect(diff < 1e-5, f"{key}{s}-cloud", diff)
        errors = [norm(f["j"]/k0+f["u"]) for v, f in matched.items()
                  if (key, s, v) != ("A", 19, (24, 0, 0))]
        transverse = max(f["transverse"] for f in matched.values())
        scores.expect((max(errors) < 1e-3 if s == 19 else max(errors) > 1e-3),
                      f"{key}{s}-held", max(errors), "transverse", transverse, "n", len(errors))
    near = [v for v in point if point[v]["r"] == 12]
    miss = max(norm(results[19, "preview"][v]["j"]-point[v]["j"]) for v in near)
    scores.expect(miss > .005, f"{key}-preview", miss)
    a, b = [max(abs(results[19, k][v]["radial"]) for v in near) for k in ("axes", "round")]
    scores.expect(a > 10*b, f"{key}-round", a, b, a/b)
    return k0, {(kind, d): results[19, kind][d, 0, 0]["steady"]
                for kind in ("walk", "point") for d in PROBES}


def pairs(root, key, scores, k0):
    g = GROUPS[key]
    for kind in PAIRS:
        r, data = load(root, f"{key}-19-{kind}")
        t = r.steps
        current = lambda place: np.array(r.current(data, t, place))
        measured = sum(np.outer(current(add(g.center, e)), e)*float(w)/2
                       for e, w in links(19))
        target = np.zeros((3, 3))
        inputs = sources(g, kind)
        mu = lambda q: q*k0*Q/AREA
        for _, p, q in inputs:
            d = np.subtract(p, g.center)
            target += mu(q)*(3*np.outer(d, d)/(d@d)-np.eye(3))/norm(d)**3
        # Three orthogonal tests in a basis aligned with the sources.
        u = np.array(g.offset)/24
        v = np.cross(u, [0, 0, 1])
        v /= norm(v)
        w = np.cross(u, v)
        signs = u@measured@u > 0 > max(v@measured@v, w@measured@w)
        tide = norm(measured-target, 2)/norm(target, 2)
        scores.expect(tide < .002 and signs, f"{key}-{kind}-tide", tide,
                      "normalized eigenvalues", np.linalg.eigvalsh((measured+measured.T)/2)
                      /norm(target, 2))
        errors = []
        for h in (*OFFSETS, (0, 0, 0)):
            x = add(g.center, h)
            predicted = np.zeros(3)
            for _, p, q in inputs:
                d = np.subtract(p, x)
                predicted += mu(q)*d/norm(d)**3
            if not any(h) and kind == "equal":
                residual = norm(current(x))*24**2/mu(g.strength)
                scores.expect(residual < 1e-5, f"{key}-midpoint", residual)
            elif any(h):
                errors.append(norm(current(x)-predicted)/norm(predicted))
            else:
                print("  unequal midpoint", norm(current(x)-predicted)/norm(predicted))
        scores.expect(max(errors) < .001, f"{key}-{kind}-offset", max(errors))


def ideal(g, shape, d, times):
    # The integral of x^8(1-x)^8 is evaluated from a separate polynomial
    # on the nearer side of the transition to avoid large cancellations.
    def step(t):
        x = np.clip(t/g.rise, 0., 1.)
        u = np.minimum(x, 1-x)
        y = sum(((-1)**i*math.comb(8, i)*17*math.comb(16, 8)/(9+i))*u**(9+i)
                for i in range(9))
        return np.where(x < .5, y, 1-y)

    def slope(t):
        x = np.clip(t/g.rise, 0., 1.)
        return 17*math.comb(16, 8)*(x*(1-x))**8/g.rise

    p = np.zeros(len(times))
    j = np.zeros((len(times), 3))
    deficit = np.zeros(len(times)-1)
    for (wait, origin), weight in cloud(19, shape).items():
        offset = np.subtract((d, 0, 0), origin)
        radius = norm(offset)
        tr = times-wait-radius
        a = float(weight)*Q*g.strength/AREA
        rate = a*(step(tr)-step(tr-g.switch))
        derivative = a*(slope(tr)-slope(tr-g.switch))
        p += rate/radius
        j -= np.outer(rate+radius*derivative, offset/radius**3)
        half = (tr[1:]+tr[:-1])/2
        deficit += a*(slope(half)-slope(half-g.switch))/radius
    return p, j, deficit


def error(measured, target):
    magnitude = lambda x: abs(x) if x.ndim == 1 else norm(x, axis=1)
    return np.max(magnitude(measured-target))/np.max(magnitude(target))


def series(r, data, g, d):
    loc = add(g.center, (d, 0, 0))
    t = np.arange(r.steps+1)*r.dt
    p = np.array([data[k, loc] for k in range(len(t))])
    j = np.array([r.current(data, k, loc) for k in range(len(t))])
    shortage = np.diff(p)/r.dt
    return t, p, j, shortage


def pulses(root, key, scores, steady):
    g = GROUPS[key]
    inside, edges = box(g)
    for kind in PULSE:
        shape = kind.removeprefix("pulse_")
        r, data = load(root, f"{key}-19-{kind}")
        cross = {}
        errors = []
        reversal = []
        for d in PROBES:
            t, p, j, deficit = series(r, data, g, d)
            ref = ideal(g, shape, d, t)
            errors.append([error(x, y) for x, y in zip((p, j, deficit), ref)])
            scale = steady[shape, d]
            i = np.flatnonzero(p >= scale/2)[0]
            cross[d] = t[i-1]+r.dt*(scale/2-p[i-1])/(p[i]-p[i-1])
            reversal.append(np.max(j[:, 0]) > 0 and np.min(j[:, 0]) < 0)
        peak = np.max(errors, axis=0)
        speed = (96-16)/(cross[96]-cross[16])
        scores.expect(np.all(peak < .05), f"{key}-{kind}-series", peak)
        scores.expect(all(reversal) and .98 < speed < 1.02, f"{key}-{kind}-transit",
                      speed, "reversals", sum(reversal))
        final = math.fsum(data[r.steps, x]-data[r.steps-1, x] for x in inside)/r.dt
        losses = math.fsum(r.source.values())*r.dt
        outward = math.fsum(a*(data[t, y]-data[t, x])
                            for t in range(r.steps) for x, y, a in edges)*r.dt
        budget = abs(losses+outward-final)/losses
        scores.expect(budget < 1e-9, f"{key}-{kind}-balance", budget, "net shortage", final,
                      "losses", losses)
        del data, r
        gc.collect()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--first", action="store_true", help="group A only")
    args = parser.parse_args()
    scores = Scores()
    k0 = None
    for key in GROUPS:
        if args.first and key != "A":
            continue
        k0, steady = static(args.folder, key, scores, k0)
        pairs(args.folder, key, scores, k0)
        pulses(args.folder, key, scores, steady)
    scores.summary()


if __name__ == "__main__":
    main()
