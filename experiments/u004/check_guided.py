"""U-004a.11. Positive delays, parity, a translation kernel and independent shot noise."""
import argparse
import cmath
from fractions import Fraction as F
import math

import mpmath as mp
import sympy as sp

from wave_cases import require


def sample(j, a):
    """Probability at the integer j for a profile whose center is phase a."""
    x = j-a
    if x == 1 or x == -1:
        return .25
    arg = math.pi*float(a)/2
    c = math.sin(arg) if j % 2 else math.cos(arg)
    return (2*c/(math.pi*float(1-x*x)))**2


def window(q):
    x = abs(q)
    return ((math.pi-x)*math.cos(x)+math.sin(x))/math.pi if x < math.pi else 0.


def omitted(width, k=0):
    # |j-a| >= |j|-1 >= width on omitted indices. Compare with an integral.
    return 2*(width-1)**(k-3)/(3-k)


def check_profile(phases):
    mp.mp.dps = 30
    cutoff = 384
    errors, deficits = [], []
    for phase in phases:
        a = mp.mpf(phase.numerator)/phase.denominator
        profile = {j: sample(j, phase) for j in range(-cutoff, cutoff+1)}
        for j in range(-4, 5):
            real = lambda q: ((mp.pi-q)*mp.cos(q)+mp.sin(q))*mp.cos((j-a)*q)/mp.pi**2
            integral = float(mp.quad(real, [0, mp.pi]))
            errors.append(abs(integral-profile[j]))
        for k, target in enumerate((1., 0., 1.)):
            s = math.fsum(p*float(j-phase)**k for j, p in profile.items())
            require(abs(s-target) <= omitted(cutoff, k)+1e-14, "moment")
        deficits.append(1-math.fsum(profile.values()))
        for k in (0., .325, 1.4, 2.7, math.pi):
            u = sum(p*cmath.exp(-1j*k*j) for j, p in profile.items())
            require(abs(u-window(k)*cmath.exp(-1j*k*float(phase))) <=
                    omitted(cutoff)+1e-14, "phase")
    require(max(errors) < 2e-14, "coefficient")
    print("Fourier coefficients", len(errors), "max error", max(errors),
          "largest tail", max(deficits), "bound", omitted(cutoff))


def state_filter():
    # Stop with probability 1/4 before a step. Direction persists with probability 3/4.
    x, t = sp.symbols("x t")
    q = sp.Rational(1, 4)
    M = (1-q)*sp.Matrix([[1-q, q], [q, 1-q]])*sp.diag(x*t**2, t**2/x)
    T = sp.factor((sp.Matrix([[q/2, q/2]])*(sp.eye(2)-M).inv()*sp.ones(2, 1))[0])
    require(sp.denom(T).subs({x: 1, t: 1}) != 0 and T.subs({x: 1, t: 1}) == 1, "filter")
    for k, w in ((.3, 1.), (2*math.pi/3, math.pi/3), (1., .2)):
        z, r = cmath.exp(-1j*k), cmath.exp(1j*w)
        f = g = 1.
        for _ in range(160):
            u, v = z*r*r*f, r*r*g/z
            f, g = .25+.75*(.75*u+.25*v), .25+.75*(.25*u+.75*v)
        require(abs(complex(T.subs({x: z, t: r}))-(f+g)/2) < 1e-12, "persistent")
        factor = math.cos(k)*r*r
        direct = sum(.25*(.75*factor)**n for n in range(160))
        require(abs(direct-.25/(1-.75*factor)) < 1e-12, "isotropic")
    print("two rational stop filters checked at three points")


def schedule(p, n):
    require(n > 3*abs(p), "clean speed interval")
    free = n//2-abs(p)
    delay, sites = 0., 0
    for s in range(n):
        a = F((p*s) % n, n)
        for j in range(-256, 257):
            m = max(1, (abs(j)+free-1)//free)
            require(2*abs(j+p*m) <= n*m, "travel")
            delay += sample(j, a)*m
            sites += 1
    upper = n*(1+math.sqrt(2)/free)
    require(delay <= upper, "clock")
    print("path", p, n, "route checks", sites, f"partial mean steps {delay:.6g} upper {upper:.6g}")


def finite_cap(width):
    # Fold missing mass onto the anchor. Compute one specific resonance.
    x, w = 2*math.pi/3, math.pi/3
    total = 0j
    for s in range(8):
        a = F(s, 8)
        u = [(j, sample(j, a)) for j in range(-width, width+1)]
        fid = math.fsum(p for _, p in u)
        proj = sum(p*cmath.exp(-1j*x*j) for j, p in u)+(1-fid)
        total += cmath.exp(1j*w*s)*proj
    require(abs(total) <= 16*omitted(width)+1e-13, "cap")
    return abs(total)


def noise():
    h = 1/4
    p0, p1 = sample(0, F(0)), sample(1, F(0))
    floor = 2*h*h*(2*p0*p1+p1*p1)
    require(floor > .03, "three-way contrast")
    # Pairwise variance on a same-time five-site choice with omitted mass folded to zero.
    probs = {j: sample(j, F(0)) for j in range(-2, 3)}
    probs[0] += 1-sum(probs.values())
    integral = 0.
    for index in range(17):
        k = 2*math.pi*index/17
        mean = sum(p*cmath.exp(-1j*k*j) for j, p in probs.items())
        integral += h**2*(1-abs(mean)**2)/17
    require(abs(integral-h**2*(1-sum(p*p for p in probs.values()))) < 1e-14, "variance")
    require(integral >= floor, "bound")
    print("one launch per cycle lower bound", floor, "five-site control", integral)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["simple", "reserve"])
    extra = parser.parse_args().mode == "reserve"
    phases = [F(0), F(1, 2)]
    if extra:
        phases += [F(1, 8), F(3, 10), F(5, 8), F(11, 12)]
    check_profile(phases)
    state_filter()
    for speed in ([(-1, 8), (1, 10), (2, 7)] if extra else [(-1, 8)]):
        schedule(*speed)
    for width in (4, 8, 16, 32, 64):
        print("cap", width, "jump resonance", finite_cap(width))
    noise()
