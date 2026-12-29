"""Fixed optical direction, freely falling equal-arm response and null spaces."""

import lal
import numpy as np


GPS = 1187008882.43
RA, DEC = np.radians([197.450374, -23.381495])
SITES = tuple(lal.CachedDetectors[idx] for idx in
              (lal.LHO_4K_DETECTOR, lal.LLO_4K_DETECTOR, lal.VIRGO_DETECTOR))


def basis(lon, lat):
    up = np.array([np.cos(lon)*np.cos(lat), np.sin(lon)*np.cos(lat), np.sin(lat)])
    east = np.array([-np.sin(lon), np.cos(lon), 0.])
    return up, east, np.cross(up, east)


def arms(site):
    """Independently construct the arms from geodetic data."""
    frame = site.frDetector
    up, east, north = basis(frame.vertexLongitudeRadians, frame.vertexLatitudeRadians)
    vectors = []
    for axis in ["x", "y"]:
        az = getattr(frame, axis+"ArmAzimuthRadians")
        alt = getattr(frame, axis+"ArmAltitudeRadians")
        vectors.append(np.cos(alt)*(np.cos(az)*north+np.sin(az)*east)+np.sin(alt)*up)
    return np.array(vectors)


def geometry(epoch=GPS):
    t = lal.LIGOTimeGPS(epoch)
    sidereal = lal.GreenwichMeanSiderealTime(t)
    src, p, q = basis(RA-sidereal, DEC)
    delays, antenna = [], []
    for site in SITES:
        d = site.response
        x, y = arms(site)
        approx = (np.outer(x, x)-np.outer(y, y))/2
        assert np.max(abs(approx-d)) < 4e-7
        dt = lal.TimeDelayFromEarthCenter(site.location, RA, DEC, t)
        delays.append(dt)
        assert abs(dt+src@site.location/lal.C_SI) < 1e-11
        row = [src@d@src, p@d@p-q@d@q, -2*p@d@q]
        extra = lal.ComputeDetAMResponseExtraModes(d, RA, DEC, 0., sidereal)
        assert np.max(abs(np.array(row)-np.array(extra)[[3, 0, 1]])) < 1e-10
        antenna.append(row)
    return np.array(delays), np.array(antenna), src


def finite_scalar(f, g=1., epoch=GPS):
    """Normalized to n.D.n at zero frequency, removing each arm's mean light delay."""
    _, _, src = geometry(epoch)
    columns = []
    for site in SITES:
        u = -arms(site)@src
        length = 2*np.array([site.frDetector.xArmMidpoint, site.frDetector.yArmMidpoint])
        z = 2*np.pi*f*length/lal.C_SI
        travel = (np.sinc((1-u)*z/(2*np.pi))*np.exp(-.5j*(1+u)*z)
                  +np.sinc((1+u)*z/(2*np.pi))*np.exp(.5j*(1-u)*z))/2
        columns.append((np.array([1, -1])@(travel*(g+u**2)))/2)
    return np.array(columns)


def projectors(responses, noise):
    """Orthogonal complements in the same whitened detector space."""
    a = responses/noise[:, None]
    nulls = []
    for cols in [a[:, :1], a[:, 1:]]:
        q, _ = np.linalg.qr(cols)
        assert np.linalg.matrix_rank(cols) == cols.shape[1]
        nulls.append(np.eye(3)-q@q.T)
    return np.stack([np.eye(3), *nulls])


def synthetic():
    delays, a, _ = geometry()
    assert np.linalg.matrix_rank(a) == 3
    print("order H1 L1 V1", "geocenter delays/s", delays)
    print("scalar, plus, cross", a, sep="\n")
    noise = np.array([2., 1., 3.])
    ident, scalar, tensor = projectors(a, noise)
    s = (1+3j)*a[:, 0]/noise
    t = (a[:, 1]+.8j*a[:, 2])/noise
    assert np.linalg.norm(scalar@s) < 1e-10 and np.linalg.norm(tensor@t) < 1e-10
    assert np.linalg.norm(scalar@(s*[1, -1, 1])) > .1
    assert np.linalg.norm(tensor@s) > .05 and np.linalg.norm(scalar@t) > .05
    print("detector-sign, rank and both ideal null tests passed")
    for offset in [0, -3, -30]:
        dt, response, _ = geometry(GPS+offset)
        dd = np.max(abs(dt-delays))
        print("time", offset, "max delay shift/us %.4g, pattern changes" % (dd*1e6),
              np.max(abs(response-a), axis=0))
        for f in [0, 96, 220]:
            shifted = finite_scalar(f, epoch=GPS+offset)*np.exp(-2j*np.pi*f*(dt-delays))
            print("  Hz", f, "relative change", np.round(abs(shifted/a[:, 0]-1), 6))


if __name__ == "__main__":
    synthetic()
