"""Fixed common filtering and detector null combinations on GW170817 public strain."""

import argparse
from io import BytesIO
from pathlib import Path

import h5py
import lal
import lalsimulation as lalsim
import numpy as np
from scipy import signal

from antenna import GPS, geometry, projectors
from get_event import NAMES, filename


START = 1187007040
RATE = 4096
WINDOW = 64
NSAMP = RATE*WINDOW
COAL = GPS-int(GPS)+54
OFFSETS = np.r_[np.arange(-1120, -207, 8), 0]
SCAN = np.arange(-163, 164)/RATE
BANDS = {"primary": (40, 96), "reserve": (96, 220),
         "total": (40, 220), "cut": (40, 220)}
DF = 1/WINDOW


def read(folder):
    result = []
    for name in NAMES:
        # Read the compressed file sequentially to avoid many tiny NAS requests.
        with h5py.File(BytesIO((folder/filename(name)).read_bytes()), "r") as handle:
            stream = handle["strain/Strain"]
            assert stream.attrs["Xstart"] == START
            assert stream.attrs["Xspacing"] == 1/RATE
            assert stream.shape == (2048*RATE,)
            q = handle["quality/simple/DQmask"][...]
            assert np.all((q & 15) == 15)
            assert np.array_equal(np.flatnonzero(q != 127),
                                  [1840, 1841, 1842, 1843] if name == "L1" else [])
            samples = stream[...]
            print(name, "finite", np.isfinite(samples).mean(),
                  "peak abs", np.nanmax(abs(samples)))
            assert np.all(np.isfinite(samples))
            result.append(samples)
    return np.array(result)


def weighting(data, f):
    x, psd = signal.welch(data[:, :640*RATE], fs=RATE, window="hann",
                          nperseg=8*RATE, noverlap=4*RATE, average="median")
    band = (x >= f[0]-1) & (x <= f[-1]+1)
    assert np.all(psd[:, band] > 0)
    return np.exp(np.interp(f, x[band], np.log(psd[:, band]).mean(axis=0)))


def template(indices):
    mass = 1.1975*2**.2*lal.MSUN_SI
    h = lalsim.SimInspiralTaylorF2(0, DF, mass, mass, 0, 0, 25, 256, 0,
                                    40e6*lal.PC_SI, lal.CreateDict())
    assert h.f0 == 0 and h.deltaF == DF
    return h.data.data[indices].copy()


def choose(which):
    lo, hi = BANDS[which]
    indices = np.arange(lo*WINDOW, hi*WINDOW)
    if which == "cut":
        indices = indices[(indices < 104*WINDOW) | (indices >= 164*WINDOW)]
    return indices


def common_transform(spectra, indices, reference, delays):
    """Direct Fourier sum in the scan window. Input shape [epoch, site, frequency]."""
    f = indices*DF
    lag = COAL+delays
    weights = 4*DF*reference.conj()*np.exp(2j*np.pi*np.outer(lag, f))
    samples = np.exp(2j*np.pi*np.outer(f, SCAN))
    return (spectra*weights)@samples


def features(data, indices):
    delays, response, _ = geometry()
    weight = template(indices)/weighting(data, indices*DF)
    window = signal.windows.tukey(NSAMP, .1)
    stack = []
    for offset in OFFSETS:
        first = (int(GPS)-54+offset-START)*RATE
        segment = data[:, first:first+NSAMP]
        stack.append(np.fft.rfft(segment*window, axis=-1)[:, indices]/RATE)
    return common_transform(np.array(stack), indices, weight, delays), response


def evaluate(series, response):
    # Each component has unit single-quadrature scale for isotropic Gaussian noise.
    noise = np.median(abs(series[:-1, :, 163]), axis=0)/np.sqrt(2*np.log(2))
    whitened = series/noise[:, None]
    proj = projectors(response, noise)
    norms = np.linalg.norm(whitened, axis=1)
    peak = np.argmax(norms, axis=1)
    y = whitened[np.arange(len(whitened)), :, peak]
    values = np.linalg.norm(proj@y.T, axis=1).T
    assert np.allclose(values[:, 0], np.max(norms, axis=1))
    ratio = y[-1]*noise
    print("scales", noise, "event filtered relative to L1", ratio/ratio[1])
    print("event peak shift/ms", SCAN[peak[-1]]*1000, "controls", len(values)-1)
    print("full, outside scalar, outside tensor")
    print("event", values[-1], "off median", np.median(values[:-1], axis=0))
    largest = np.max(values[:-1], axis=0)
    print("off max", largest, "off >= event", (values[:-1] >= values[-1]).sum(axis=0))
    stresstest = values[-1, 1]-.1*values[-1, 0]
    print("distance fraction %.5f residual after stress %.5f" %
          (values[-1, 1]/values[-1, 0], stresstest))
    decision = (np.all(values[-1, :2] > np.maximum(6, largest[:2])) and values[-1, 2] < 5)
    print("registered criteria", bool(decision))
    return dict(amplitude=y, noise=noise, peak=SCAN[peak], scores=values)


def synthetic():
    delays, response, _ = geometry()
    indices = choose("primary")
    h = template(indices)
    # Delay at each site in independent synthetic data. Include time offset.
    offset = 47/RATE
    travel = np.exp(-2j*np.pi*np.outer(COAL+offset+delays, indices*DF))
    signals = np.stack([response[:, 0]*(.7-.4j),
                        response[:, 1]-1j*response[:, 2]])
    raw = h*travel*signals[:, :, None]
    z = common_transform(raw, indices, 1e48*h, delays)
    proj = projectors(response, np.ones(3))
    for i, rows in enumerate(z):
        best = np.argmax(np.linalg.norm(rows, axis=0))
        assert SCAN[best] == offset
        assert np.linalg.norm(proj[i+1]@rows)/np.linalg.norm(rows) < 1e-10
        assert np.linalg.norm(proj[2-i]@rows)/np.linalg.norm(rows) > .05
    # A spectrally varying arbitrary scalar waveform must still cancel.
    wobble = np.cos(indices/17)+.2j*np.sin(indices/11)
    y = common_transform(raw[:1]*wobble, indices, 1e48*h, delays)[0]
    assert np.linalg.norm(proj[1]@y)/np.linalg.norm(y) < 1e-10
    print("common filter injection and fractional arrival checks passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=["synthetic", *BANDS])
    parser.add_argument("directory", type=Path, nargs="?")
    args = parser.parse_args()
    if args.group == "synthetic":
        synthetic()
    else:
        assert args.directory
        scores = evaluate(*features(read(args.directory), choose(args.group)))
        np.savez(args.directory/f"{args.group}.npz", offsets=OFFSETS, **scores)
