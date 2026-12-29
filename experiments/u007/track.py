"""Null energy along a leading frequency track. No matched phases."""

import argparse
from pathlib import Path

import lal
import numpy as np
from scipy import signal

from antenna import GPS, geometry
from event_filter import COAL, DF, NSAMP, OFFSETS, RATE, START, WINDOW, read


FS = 1024
BINS = np.arange(25*WINDOW, 300*WINDOW)
FREQ = BINS*DF
CHIRP = 1.1975*lal.MTSUN_SI
CONSTANT = 5/256*CHIRP**(-5/3)*np.pi**(-8/3)


def noise(data):
    f, psd = signal.welch(data[:, :640*RATE], fs=RATE, window="hann", nperseg=8*RATE,
                          noverlap=4*RATE, average="median")
    return np.exp(.5*np.array([np.interp(FREQ, f, np.log(p)) for p in psd]))


def projector(scale, antenna):
    """Whitening maps the scalar column directly and the tensor normal inversely."""
    a = antenna[:, :1]/scale
    n = np.cross(antenna[:, 1], antenna[:, 2])[:, None]*scale
    a /= np.linalg.norm(a, axis=0)
    n /= np.linalg.norm(n, axis=0)

    def apply(z):
        return np.stack([z, z-a*np.sum(a*z, axis=0), n*np.sum(n*z, axis=0)])
    return apply


def waveform():
    # PCG64 independent real and imaginary values need no chirp phasing.
    rng = np.random.default_rng(2026122904)
    return rng.standard_normal((3, len(FREQ)))+1j*rng.standard_normal((3, len(FREQ)))


def synthetic():
    dt, a, _ = geometry()
    scale = 1+np.arange(1, 4)[:, None]*np.cos(FREQ[None, :]/7)**2
    project = projector(scale, a)
    z = waveform()
    scalar = a[:, :1]*z[0]/scale
    tensor = (a[:, 1:]@z[1:])/scale
    for i, source in enumerate([scalar, tensor], 1):
        phase = np.exp(-2j*np.pi*np.outer(dt, FREQ))
        y = project(source*phase/phase)
        error = np.linalg.norm(y[i])/np.linalg.norm(y[0])
        other = np.linalg.norm(y[3-i])/np.linalg.norm(y[0])
        print("test", i, "cancellation %.3g wrong model %.4g" % (error, other))
        assert error < 1e-10 and other > .05


def tracks(limit=220, reverse=False):
    rows = []
    t_start, t_end = CONSTANT*40**(-8/3), CONSTANT*limit**(-8/3)
    for lo, hi, duration in [(40, 60, 1), (60, 90, .5), (90, 140, .25), (140, 220, .125)]:
        if lo >= limit:
            continue
        first = CONSTANT*lo**(-8/3)
        last = CONSTANT*min(hi, limit)**(-8/3)
        ticks = np.arange(first-duration/8, last, -duration/4)
        for before in ticks:
            f = (CONSTANT/before)**(3/8)
            mid = COAL-(t_start+t_end-before if reverse else before)
            width = round(duration*FS)
            center = round(mid*FS)
            window = np.hanning(width)
            window /= np.sqrt(FS*np.sum(window**2))
            bins = np.flatnonzero(abs(np.arange(width)-f*duration) <= 1.5)
            assert len(bins) == 3
            sl = slice(center-width//2, center+width//2)
            assert sl.start > 0 and sl.stop < WINDOW*FS
            rows.append((sl, window, bins))
    return rows


def measures(residual, masks):
    spectrum = np.zeros((3, 3, WINDOW*FS), dtype=complex)
    spectrum[:, :, BINS] = residual
    samples = np.fft.ifft(spectrum, axis=-1)*FS*np.sqrt(2)
    scores = {}
    for key, rows in masks.items():
        out = np.zeros(3)
        for sl, window, bins in rows:
            z = np.fft.fft(samples[:, :, sl]*window, axis=-1)[:, :, bins]
            out += np.sum(abs(z)**2, axis=(1, 2))
        scores[key] = out
    return scores


def segment(data, offset, scale, cut):
    first = (int(GPS)-54+offset-START)*RATE
    taper = signal.windows.tukey(NSAMP, .1)
    if cut:
        sep = abs(np.arange(NSAMP)/RATE-54)
        taper *= .5-.5*np.cos(np.pi*np.clip(2*(sep-2.5), 0, 1))
    return np.fft.rfft(data[:, first:first+NSAMP]*taper)[:, BINS]/RATE/scale


def evaluate(data, group):
    delays, a, _ = geometry()
    if group == "primary":
        masks = {"full": tracks()}
    elif group == "control":
        masks = {"early": tracks(90), "reverse": tracks(reverse=True)}
    elif group == "timing":
        delays += [.001, 0, -.001]
        masks = {"timing": tracks()}
    elif group == "cut":
        masks = {"cut": tracks(80)}
    else:
        raise ValueError(group)
    print("window counts", {k: len(v) for k, v in masks.items()})
    phase = np.exp(2j*np.pi*np.outer(delays, FREQ))
    scale = noise(data)
    apply = projector(scale, a)
    scores = {key: [] for key in masks}
    for offset in OFFSETS:
        raw = segment(data, offset, scale, group == "cut")
        projected = apply(raw*phase)
        if offset in [-1120, -800, -400]:
            # Add an independent random spectrum, at each site with the sky delay.
            injection = a[:, :1]*waveform()[0]/scale/phase
            injection *= 3*np.linalg.norm(raw)/np.linalg.norm(injection)
            change = apply((raw+injection)*phase)-projected
            assert np.linalg.norm(change[1])/np.linalg.norm(projected[1]) < 1e-10
            assert np.linalg.norm(change[0])/np.linalg.norm(projected[0]) > 2.9
        for key, row in measures(projected, masks).items():
            scores[key].append(row)
    return {key: np.array(rows) for key, rows in scores.items()}


def report(values):
    control, event = values[:-1], values[-1]
    med = np.median(control, axis=0)
    disp = 1.4826*np.median(abs(control-med), axis=0)
    delta = (event-med)/disp
    lo, hi = np.min(control, axis=0), np.max(control, axis=0)
    print("event", event, "median", med)
    print("controls min", lo, "max", hi)
    print("scaled deltas", delta, "off >= on", np.sum(control >= event, axis=0))
    ok = (np.all(event[:2] > hi[:2]) and delta[1] > 4 and lo[2] <= event[2] <= hi[2])
    print("meets excess criteria", bool(ok))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=["synthetic", "primary", "control", "cut", "timing", "reserve"])
    parser.add_argument("directory", type=Path, nargs="?")
    args = parser.parse_args()
    if args.group == "synthetic":
        synthetic()
    else:
        data = read(args.directory)
        groups = ["control", "cut", "timing"] if args.group == "reserve" else [args.group]
        for group in groups:
            result = evaluate(data, group)
            for name, rows in result.items():
                print(name)
                report(rows)
            np.savez(args.directory/("track-"+group+".npz"), offsets=OFFSETS, **result)
