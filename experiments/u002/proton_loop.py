"""U-002c.04. Mechanical and magnetic moments of the prepared line."""

from dataclasses import dataclass
from fractions import Fraction as F
import math

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ellipe, ellipeinc

GP = 5.5856946893
LAMBDA_FM = .210308910051
R_FM = .84075
RATIO = R_FM/LAMBDA_FM
ALPHA = 7.2973525643e-3
FITTED_S = math.sqrt(1-2/GP)


def check_static():
    for k in (F(1, 3), F(1), F(2), -F(5, 3)):
        mass, e, L, area, c = map(F, (7, 1, 3, 2, 11))
        tension = mass*c*c/(2*L)
        flow = 2*k/(1+k*k)
        mu = -e*c*k*area/L
        spin = -2*tension*flow*area/c
        if 2*mass*mu/(e*spin) != 1+k*k or (abs(k) <= 1) != (1+k*k <= 2):
            raise AssertionError("gyromagnetic factor")
    for k in [1., math.sqrt(GP-1)]:
        radius = (1+k*k)/(2*k)
        print("static k", k, "factor", 1+k*k, "radius", radius,
              "fm", radius*LAMBDA_FM)


def shape(eta):
    length = 4*ellipe(1-eta*eta)
    area_scale = 2*math.pi*eta/length
    def integrand(t):
        a, b = math.sin(t)**2, math.cos(t)**2
        return (b+eta**2*a)*math.sqrt(a+eta**2*b)
    rms = math.sqrt(4*quad(integrand, 0., math.pi/2, epsabs=1e-13,
                           epsrel=1e-13)[0]/length)
    return length, area_scale, rms


@dataclass(frozen=True)
class Loop:
    s: float
    eta: float

    def forecast(self):
        length, area_scale, rms = shape(self.eta)
        g = 2/(1-self.s**2)
        scale = g/area_scale
        radius = math.sqrt(1+self.s**2)*scale*rms/2
        return g, radius, length*scale

    def sample(self, n):
        # Return arclength/L, C/L, unit tangent, d sigma/L.
        length = 4*ellipe(1-self.eta**2)
        angle = 2*math.pi*np.arange(n)/n
        co, si = np.cos(angle), np.sin(angle)
        v = np.hypot(si, self.eta*co)
        C = np.column_stack((co, self.eta*si, 0*si))/length
        a = np.column_stack((-si, self.eta*co, 0*si))/v[:, None]
        m = 1-self.eta**2
        u = (ellipeinc(angle+math.pi/2, m)-ellipe(m))/length
        return u, C, a, v*(2*math.pi/n)/length

    def integrate(self, n):
        u, C, a, w = self.sample(n)
        x = (C[:, None, :]+self.s*C[None, :, :])/2
        momentum = (self.s*a[None, :, :]-a[:, None, :])/2
        current = -a[:, None, :]
        mean = lambda v: w@v@w
        spin = mean(np.cross(x, momentum)[:, :, 2])
        mu = mean(np.cross(x, current)[:, :, 2])/2
        radius = math.sqrt(mean(np.sum(x*x, axis=2)))
        length = .5/abs(spin)
        return 2*mu/spin, radius*length, length


def fitted():
    f = lambda eta: Loop(FITTED_S, eta).forecast()[1]-RATIO
    eta = brentq(f, .3, 1., xtol=1e-14)
    return Loop(FITTED_S, eta)


if __name__ == "__main__":
    print("target magnetic, radius", GP, RATIO)
    check_static()
    for trial in [Loop(.2, 1.), Loop(FITTED_S, 1.), fitted()]:
        pred = trial.forecast()
        print(trial, "g, R/lambda, L/lambda", pred)
        print("fm", pred[1]*LAMBDA_FM, "discrepancies",
              pred[0]/GP-1, pred[1]/RATIO-1)
        for n in (64, 128):
            direct = trial.integrate(n)
            err = np.max(abs(np.array(direct)/pred-1))
            print("  angular order", n, "difference", err)
            if not err < 1e-7:
                raise AssertionError("moment comparison")
