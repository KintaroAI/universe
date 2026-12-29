"""U-002c.05. Maxwell harmonics from prescribed one-way currents."""

import math

import numpy as np
from scipy.integrate import quad
from scipy.special import ellipe, ellipeinc, jv, jvp

from proton_loop import ALPHA, FITTED_S, Loop, fitted


def require(ok, item):
    if not ok:
        raise AssertionError(item)


def sky(m):
    z, w = np.polynomial.legendre.leggauss(m)
    angle = (math.pi/m)*np.arange(2*m)
    h = np.sqrt(1-z*z)
    rays = np.column_stack((np.outer(h, np.cos(angle)).ravel(),
                            np.outer(h, np.sin(angle)).ravel(),
                            np.repeat(z, 2*m)))
    weights = np.repeat(w*math.pi/m, 2*m)
    return rays, weights


def amplitude(loop, rays, mode, order, cover=1):
    v, C, a, weights = loop.sample(order)
    q = 2j*math.pi*mode
    # D(v)=s*C(v), with C periodic once in v. The cover control
    # separately repeats the *first* curve at unit speed.
    phase_d = q*(v[None, :]-loop.s*(rays@C.T))
    second = np.exp(phase_d)@weights
    phase_c = -q*(v[None, :]+rays@C.T)/cover
    repeats = np.mean(np.exp(-q*np.arange(cover)/cover))
    first = repeats*(np.exp(phase_c)@(a*weights[:, None]))
    return -first*second[:, None]


def angular(loop, modes, order, cover=1):
    rays, weights = sky(order)
    result = []
    for mode in modes:
        a = amplitude(loop, rays, mode, 5*order, cover)
        perp = a-np.sum(a*rays, axis=1)[:, None]*rays
        result.append(weights@np.sum(abs(perp)**2, axis=1))
    return np.asarray(result)


def direct(loop, rays, mode, order=256):
    # Time covers [0, L/(2c)). Invert elliptic arclength numerically
    # at 2*order nodes. Then sample physical current at x(sigma,t).
    m = 1-loop.eta**2
    L = 4*ellipe(m)
    positions = np.arange(2*order)/(2*order)
    phi = positions*2*math.pi
    for iteration in range(14):
        arc = ellipeinc(phi+math.pi/2, m)-ellipe(m)
        diff = arc-positions*L
        phi -= diff/np.hypot(np.sin(phi), loop.eta*np.cos(phi))
    require(np.max(abs(diff)) < 1e-11, "arclength inversion")
    C = np.column_stack((np.cos(phi), loop.eta*np.sin(phi), phi*0))/L
    velocity = np.column_stack((np.sin(phi), -loop.eta*np.cos(phi), phi*0))
    velocity /= np.linalg.norm(velocity, axis=1)[:, None]
    sigma = 2*np.arange(order)[None, :]
    t = np.arange(order)[:, None]
    u, v = (sigma-t) % (2*order), (sigma+t) % (2*order)
    x = .5*(C[u]+loop.s*C[v])
    times = t/(2*order)
    out = []
    for ray in rays:
        phase = 4j*math.pi*mode*(times-x@ray)
        out.append(np.mean(np.exp(phase)[:, :, None]*velocity[u], axis=(0, 1)))
    return np.array(out)


def bessel(loop, mode):
    def polar(z):
        h = math.sqrt(1-z*z)
        x = mode*h
        first = jvp(mode, x)**2+(z*jv(mode, x)/h)**2
        second = jv(mode, loop.s*x)**2
        return first*second
    return 4*math.pi*quad(polar, 0., 1., epsabs=1e-15, epsrel=2e-13)[0]


def dipole():
    directions, weights = sky(16)
    amp = .001
    osc = np.arange(256)*2*math.pi/256
    # Sinusoidal translation. Current is physical velocity in units c.
    phase = np.exp(1j*(osc[None, :]-directions[:, :1]*amp*np.sin(osc)))
    fourier = np.mean(phase*amp*np.cos(osc), axis=1)
    power = weights@(abs(fourier)**2*(1-directions[:, 0]**2))
    reference = 2*math.pi*amp**2/3
    require(abs(power/reference-1) < 1e-6, "dipole")
    print("slow dipole ratio", power/reference)


def run():
    np.set_printoptions(precision=10)
    modes = np.arange(1, 5)
    rays = np.array([[1/3, 2/3, 2/3], [0, 1., 0], [0, 0, 1.]])
    dipole()
    for loop in (Loop(0., 1.), Loop(.2, 1.), Loop(FITTED_S, 1.), fitted()):
        coarse = angular(loop, modes, 16)
        fine = angular(loop, modes, 32)
        scale = 4*math.pi*ALPHA*modes**2/loop.forecast()[2]
        diff = abs(scale@(fine-coarse))
        if loop.s:
            diff /= scale@fine
            require(diff < 1e-6, ("convergence", diff))
        else:
            require(max(scale@coarse, scale@fine) < 1e-18, "dark")
        print("s, axis", loop.s, loop.eta, "energy fractions", scale*fine,
              "sum", scale@fine, "change", diff)
        if loop.eta == 1.:
            err = max(abs(bessel(loop, m)-y) for m, y in zip(modes, fine))
            require(err < 1e-10, ("Bessel", err))
            print("Bessel integral error", err)
        errs = []
        for m in (1, 3):
            a = amplitude(loop, rays, m, 160)
            b = direct(loop, rays, m)
            errs.append(np.max(np.linalg.norm(a-b, axis=1)))
        require(max(errs) < 1e-8, ("product", errs))
        print("unfactored comparison", max(errs))
    ctrl = angular(Loop(.2, 1.), modes, 32, cover=2)
    require(max(ctrl[0::2]) < 1e-18 and min(ctrl[1::2]) > 1e-9, "double cover")
    print("double cover angular integrals", ctrl)


if __name__ == "__main__":
    run()
