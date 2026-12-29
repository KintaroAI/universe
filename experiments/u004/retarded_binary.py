"""Far-zone emission from two prescribed Kepler trajectories, without a moment expansion."""

import argparse
import itertools

import numpy as np


def coordinate(e, u, nx, ny):
    """Radius, its derivative, projected position and two derivatives in anomaly."""
    a, b = np.cos(u), np.sin(u)
    k = np.sqrt(1-e*e)*ny
    h = nx*a+k*b
    return 1-e*a, e*b, h-e*nx, k*a-nx*b, -h


def sources(e, first, speed, nx, ny, t):
    """d/dt of three independent far amplitudes, at common observer time t."""
    amplitudes = []
    for mass, scale in [(first, 1-first), (1-first, -first)]:
        # secant, phase and lapse use the emission point of this mass
        u = t
        for _ in range(9):
            r, dr, x, dx, _ = coordinate(e, u, nx, ny)
            residual = u-dr-speed*scale*x-t
            u = u-residual/(r-speed*scale*dx)
        r, dr, x, dx, ddx = coordinate(e, u, nx, ny)
        assert np.max(np.abs(u-dr-speed*scale*x-t)) < 6e-15
        dt = r-speed*scale*dx
        assert np.min(dt) > 0
        ddt = dr-speed*scale*ddx
        # delta function Jacobian r/dt, derivative in t is (1/dt) d/du
        raw = mass*(dr*dt-r*ddt)/dt**3
        # v_i² = scale² (2/r-1), companion potential = |scale|/r
        motion = mass*speed**2*scale**2*(-dr*dt-(2-r)*ddt)/dt**3
        potential = -mass*speed**2*abs(scale)*ddt/dt**3
        amplitudes.append(np.stack([raw, motion, potential]))
    return sum(amplitudes)


def power(e, fraction, speed, resolution):
    """Integrated square and two directional intensities in GR power units."""
    nz, na, nt = resolution
    z, weights = np.polynomial.legendre.leggauss(nz)
    az = (np.arange(na)+.125)*2*np.pi/na
    time = (np.arange(nt)+.25)*2*np.pi/nt
    t = time[None, :]
    mu = fraction*(1-fraction)
    unit = 32/5*mu**2*speed**4*(1+73*e**2/24+37*e**4/96)/(1-e**2)**3.5

    def moments(nx, ny):
        field = sources(e, fraction, speed, nx[:, None], ny[:, None], t).reshape(3, -1)
        return field@field.T/(unit*field.shape[1])

    net = 0
    for cosine, weight in zip(z, weights):
        b = np.sqrt(1-cosine*cosine)
        net += weight/2*moments(b*np.cos(az), b*np.sin(az))
    pole = moments(np.array([0.]), np.array([0.]))
    plane = moments(np.cos(az), np.sin(az))
    return np.stack([net, pole, plane])


def comparison(e, g, branch):
    weights = {
        "action": [1, g+.5, -(g+1)/2],
        "bare": [1, 0, 0],
        "reversed": [1, -g-.5, (g+1)/2],
    }
    a, b, d = weights[branch]
    monopole = 2*(b+d)
    factor = (5/32)*(e**2/2+e**4/8)/(1+73*e**2/24+37*e**4/96)
    # Viewed from the pole, n.n.I = 0 and only the integrated source contributes.
    return np.array([a, b, d]), np.array([1/6+(monopole+1/3)**2*factor, monopole**2*factor])


def check(e, fraction, slopes):
    speeds = [.016, .008, .004]
    base = [power(e, fraction, v, (10, 16, 256)) for v in speeds]
    fine = power(e, fraction, speeds[-1], (16, 36, 512))
    convergence = np.max(abs(base[-1]-fine))
    assert convergence < 3e-9
    print("e", e, "m1", fraction, "refinement %.5g" % convergence)
    worst = 0
    for g, branch in itertools.product(slopes, ["action", "bare", "reversed"]):
        coeffs, target = comparison(e, g, branch)
        values = [coeffs@mat@coeffs for mat in base]
        y = (4*values[1]-values[0])/3
        z = (4*values[2]-values[1])/3
        extrapolated = (16*z-y)/15
        error = abs(extrapolated[0]/target[0]-1)
        worst = max(worst, error)
        assert error < 1e-5
        assert abs(extrapolated[1]-target[1]) < 1e-8
        if e == 0:
            assert abs(extrapolated[2]-5/16) < 1e-7
            assert abs(extrapolated[0]-2/3) > .45
        if branch == "action" or (e == .6 and g == 1):
            print(" ", g, branch, "raw %.9g limit %.10g pole %.9g plane %.9g" %
                  (values[0][0], *extrapolated))
    return worst


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=["primary", "reserve"])
    args = parser.parse_args()
    if args.group == "primary":
        cases = [(e, .5, [1]) for e in [0, .3]]
    else:
        cases = [(e, .25, [-1, 0, 1]) for e in [0, .088, .6]]
    errors = [check(*case) for case in cases]
    print("max ratio error %.5g" % max(errors))
