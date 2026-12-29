"""U-002c.06. Electric cancellation and scalar power on repeated curves."""

import math

import numpy as np
from scipy.optimize import brentq
from scipy.special import ellipe, ellipeinc

from loop_light import require, sky
from proton_loop import GP, LAMBDA_FM, RATIO, Loop, shape

# SI conversions for the test. NIST CODATA 2022, see opposite_streams.md.
G, MASS, LIGHT = 6.67430e-11, 1.67262192595e-27, 299792458


def setup(r):
    if r == 1:
        return 1., 0., np.array([0.]), np.array([1.])
    s = math.sqrt((1-2/GP)*r/(r-1))
    require(0 < s < 1, "phase speed")
    h = math.sqrt(1-s*s)

    def fit(eta):
        length, area, rms = shape(eta)
        return GP*rms/(2*area)-RATIO
    eta = brentq(fit, .1, 1)
    if r == 3:
        return eta, s, np.array([s, s, 0.]), np.array([h, -h, 1.])
    if r == 5:
        return eta, s, np.array([s, s, -s, -s, 0.]), np.array([h, -h, h, -h, 1.])
    raise ValueError("covers")


def curve(eta, turns):
    m = 1-eta**2
    L = 4*ellipe(m)
    t = np.mod(turns, 1.)
    phi = 2*math.pi*t
    for _ in range(18):
        diff = ellipeinc(phi+math.pi/2, m)-ellipe(m)-L*t
        phi -= diff/np.hypot(np.sin(phi), eta*np.cos(phi))
    require(np.max(abs(diff)) < 2e-12, "arclength inversion")
    cc, ss = np.cos(phi), np.sin(phi)
    x = np.stack((cc, eta*ss, 0*ss), axis=-1)/L
    direction = np.stack((-ss, eta*cc, 0*ss), axis=-1)
    return x, direction/np.linalg.norm(direction, axis=-1, keepdims=True)


def fixed_time(r, eta, coeff, z):
    # Uniform arclength sampling in the second direction at fixed times.
    v = (np.arange(1024)+.5)/1024
    C, a = curve(eta, v)
    center, _ = curve(eta, 0.)
    results = []
    for dt in np.arange(13)/13:
        first, unit = curve(eta, v-dt)
        x = (first[None, :, :]+coeff[:, None, None]*(C-center)[None, :, :])/2
        velocity = (coeff[:, None, None]*a[None, :, :]-unit[None, :, :])/2
        current = -unit[None, :, :]
        electric = lambda f: z@np.mean(f, axis=1)
        q = electric(np.ones(x.shape[:2]))
        motion = np.mean(x, axis=(0, 1))
        charge = electric(x)
        moment = electric(np.cross(x, current))/2
        spin = np.mean(np.cross(x, velocity), axis=(0, 1))
        radius = math.sqrt(electric(np.sum((x-charge)**2, axis=2)))
        length = .5/abs(spin[2])
        results.append([q, 2*moment[2]/spin[2], radius*length, length,
                        np.linalg.norm(charge-motion)*length])
    readings = np.asarray(results)
    avg = readings.mean(axis=0)
    require(np.max(abs(readings-avg)) < 1e-9, "time stability")
    if r > 1 and eta != 1.:
        require(max(abs(avg[1]/GP-1), abs(avg[2]/RATIO-1)) < 1e-8, "moments")
    require(abs(avg[0]-1) < 1e-12 and (avg[4] > 1e-6) == (r == 3), "centers")
    return avg


def amplitudes(r, eta, coeff, z, mode, order, rays, changed=False):
    # Units of one cover p, not the full parameter period r*p.
    t, C, a, weight = Loop(0., eta).sample(order)
    k = 2j*math.pi*mode/r
    repeats = np.exp(k*np.arange(r))
    first = np.exp(-k*(t[None, :]+rays@C.T))*weight
    first *= np.mean(repeats.conj())
    A, Av = first.sum(axis=1), first@a
    if changed:
        moved, directions = curve(eta, t+1/32)
        start, _ = curve(eta, 1/32)
    B = np.zeros(len(A), complex)
    Bv = np.zeros_like(Av)
    W = np.zeros_like(A)
    # Cache identical phase factors of opposite charge.
    pieces = {}
    for j, d in enumerate(coeff):
        adjusted = changed and j == 0
        key = (d, adjusted)
        if key not in pieces:
            D, b = ((moved-start, directions) if adjusted else (C-C[0], a))
            second = np.exp(k*(t[None, :]-d*(rays@D.T)))*weight
            pieces[key] = second.sum(axis=1), d*(second@b)
        P, V = pieces[key]
        B += repeats[j]*P/r
        Bv += repeats[j]*V/r
        W += repeats[j]*z[j]*P
    scalar = A*B-np.sum(Av*Bv, axis=1)
    transverse = Av-np.sum(Av*rays, axis=1)[:, None]*rays
    return scalar, -transverse*W[:, None]


def integrate(r, eta, coeff, z, mode, polar, changed=False):
    rays, weights = sky(polar)
    total = np.zeros(2)
    for i in range(0, len(rays), 128):
        sl = slice(i, i+128)
        a, b = amplitudes(r, eta, coeff, z, mode, 8*polar, rays[sl], changed)
        total += [weights[sl]@(abs(a)**2), weights[sl]@np.sum(abs(b)**2, axis=1)]
    return total


def direct_scalar(eta, coeff, rays):
    # Work over the shorter physical period P/r. A charge label v
    # stays fixed. At each time integrate the trace stress in real space.
    n = 512
    vs = (np.arange(n)+.5)/n
    t = np.arange(n)/n
    C, a = curve(eta, vs)
    start, _ = curve(eta, 0.)
    idx = (np.arange(n)[None, :]-np.arange(n)[:, None]) % n
    acc = np.zeros(len(rays), complex)
    for d in coeff:
        X = .5*(C[idx]+d*(C-start))
        density = 1-d*np.sum(a[idx]*a[None, :, :], axis=2)
        require(np.min(density) > 0, "mechanical source")
        for k, view in enumerate(rays):
            phase = 2j*math.pi*(t[:, None]-2*X@view)
            acc[k] += np.mean(np.exp(phase)*density)/len(coeff)
    return acc


def main():
    np.set_printoptions(precision=11)
    for r in (1, 3, 5):
        eta, s, coeff, z = setup(r)
        print("covers", r, "eta, s", eta, s)
        require(abs(z.sum()-1) < 1e-12 and max(abs(z*z+coeff*coeff-1)) < 1e-12,
                "phase constraint")
        if r > 1:
            print("circle q, g, R, p, center offset", fixed_time(r, 1., coeff, z))
        readings = fixed_time(r, eta, coeff, z)
        print("q, g, R, p, center offset", readings, "in wavelength units")
        if r > 1:
            low = integrate(r, eta, coeff, z, 1, 16)
            require(max(low) < 1e-18, ("symmetry", low))
        for broken in ([False, True] if r > 1 else [False]):
            values = np.array([integrate(r, eta, coeff, z, r, k, broken)
                               for k in (16, 32, 64)])
            print("shift", broken, "integrals (scalar, electric)", values)
            if not broken:
                require(max(values[:, 1]) < 1e-18, "electric cancellation")
            if r == 1:
                require(np.max(values) < 1e-18, "stationary")
                continue
            col = int(broken)
            require(values[-1, col] > 1e-10, "absent radiation")
            require(abs(values[-2, col]/values[-1, col]-1) < 1e-6, "convergence")
            if not broken:
                p = readings[3]*LAMBDA_FM*1e-15
                loss = 4*math.pi*G*MASS/(LIGHT**2*p)*values[-1, 0]
                interval = p/(2*LIGHT)
                per_second = loss/interval
                print("fundamental loss/energy per short turn", loss)
                print("interval seconds", interval, "per Julian year",
                      per_second*31557600, "watts/kg", per_second*LIGHT**2)
        if r == 5:
            rays = np.array([[1., 0, 0], [1/3, 2/3, 2/3], [0, 0, 1.]])
            forecast, _ = amplitudes(r, eta, coeff, z, r, 512, rays)
            direct = direct_scalar(eta, coeff, rays)
            err = max(abs(forecast-direct))
            print("scalar", forecast, "direct error", err)
            require(err < 1e-7, "direct scalar")


if __name__ == "__main__":
    main()
