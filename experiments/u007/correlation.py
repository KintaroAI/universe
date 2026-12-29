"""Conditional correlation of model and complementary pixels from the phase-free masks."""

import argparse
from itertools import product
from pathlib import Path

import numpy as np

from antenna import geometry
from event_filter import OFFSETS, WINDOW, read
from track import BINS, FREQ, FS, noise, projector, segment, tracks


def pixels(spec, windows):
    pad = np.zeros((*spec.shape[:-1], WINDOW*FS), dtype=complex)
    pad[..., BINS] = spec
    times = np.fft.ifft(pad, axis=-1)*FS*np.sqrt(2)
    rows = [np.fft.fft(times[..., sl]*window, axis=-1)[..., bins]
            for sl, window, bins in windows]
    return np.concatenate(rows, axis=-1)


def score(ref, null):
    """Last two axes are detector and pixel. Leading axes broadcast."""
    cross = ref.conj()@null.swapaxes(-1, -2)
    return np.linalg.norm(cross, axis=(-1, -2))/np.linalg.norm(ref, axis=(-1, -2))


def judge(values):
    x = values[:-1]
    med = np.median(x)
    mad = 1.4826*np.median(abs(x-med))
    return np.array([values[-1], med, mad, (values[-1]-med)/mad,
                     np.max(x), np.sum(x >= values[-1])])


def exceeds(summary):
    return (summary[..., 3] > 4) & (summary[..., 5] == 0)


def compare(pieces):
    # Synchronous projections were done in frequency before computing pixels.
    results = []
    for i in [1, 2]:
        null = pieces[:, i]
        fit = pieces[:, 0]-null
        values = score(fit[-1], null)
        summary = judge(values)
        print("scalar" if i == 1 else "tensor", "observed median scaled-MAD excess max count",
              np.round(summary, 4))
        high = 0
        for j in range(len(OFFSETS)-1):
            row = score(fit[j], null[:-1])
            high += np.count_nonzero(row >= row[j]) == 1
        print("controls top against own references", high)
        results.append(values)
    ok = exceeds(judge(results[0])) and judge(results[1])[5] > 0
    print("correlation criterion", bool(ok))
    return np.stack(results)


def inject(spectra, pieces, scale, a, windows):
    apply = projector(scale, a)
    current = apply(spectra[-1])
    for signal in [1, 2]:
        allowed = current[0]-current[signal]
        sim = pixels(apply(allowed), windows)
        assert np.linalg.norm(sim[signal])/np.linalg.norm(sim[0]) < 1e-10
        # Add the allowed on-event component to each of the 115 control segments.
        injected = pieces[:-1]+sim
        change = injected[:, signal]-pieces[:-1, signal]
        assert np.linalg.norm(change)/np.linalg.norm(pieces[:-1, signal]) < 1e-10
        for test in [1, 2]:
            success = 0
            for sample in injected:
                reference = sample[0]-sample[test]
                comparison = np.concatenate([pieces[:-1, test], sample[None, test]])
                success += int(exceeds(judge(score(reference, comparison))))
            print("signal", signal, "tested null", test, "excess in", success)


def varied(spectra, scale, a):
    """Factor out constant phase changes. Only 8 sets of transfer magnitudes."""
    raw = np.stack([pixels(x, tracks()) for x in spectra])
    rows = []
    mask = tracks()
    for gain in product([.92, 1.08], repeat=3):
        u = a[:, :1]*np.array(gain)[:, None]/scale
        u /= np.linalg.norm(u, axis=0)
        # Each allowed complex response has P_ij(f) = phase_i phase_j* u_i u_j.
        linear = np.stack([pixels(u[:, None, :]*u[None, :, :]*x[None, :, :], mask)
                           for x in spectra])
        for angle in product([-.05, .05], repeat=3):
            phase = np.exp(1j*np.array(angle))
            allowed = np.einsum("i,j,bijk->bik", phase, phase.conj(), linear)
            null = raw-allowed
            rows.append([*gain, *angle, *judge(score(allowed[-1], null))])
    result = np.array(rows)
    print("gain cases", len(rows), "passing", np.sum(exceeds(result[:, -6:])))
    print("observed range", np.min(result[:, 6]), np.max(result[:, 6]),
          "excess range", np.min(result[:, 9]), np.max(result[:, 9]))
    return result


def pipeline(folder, group):
    cache = folder/"aligned.npz"
    results = {}
    if group == "gain":
        with np.load(cache) as stored:
            results["gain"] = varied(stored["spectra"], stored["scale"], geometry()[1])
    else:
        data = read(folder)
        delays, a, _ = geometry()
        scale = noise(data)
        phase = np.exp(2j*np.pi*np.outer(delays, FREQ))
        apply = projector(scale, a)
        if group == "primary":
            configs = [("primary", "full", tracks())]
        else:
            configs = [("control", "reverse", tracks(reverse=True)), ("cut", "cut", tracks(80))]
        for table, key, mask in configs:
            print("test", key)
            spectra = np.stack([segment(data, offset, scale, key == "cut")*phase
                                for offset in OFFSETS])
            pieces = np.stack([pixels(apply(x), mask) for x in spectra])
            prior = np.load(folder/("track-"+table+".npz"))[key]
            assert np.max(abs(np.sum(abs(pieces)**2, axis=(-2, -1))/prior-1)) < 1e-11
            results[key] = compare(pieces)
            if key == "full":
                inject(spectra, pieces, scale, a, mask)
                np.savez(cache, spectra=spectra, scale=scale)
    np.savez(folder/("correlation-"+group+".npz"), **results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=["primary", "reserve", "gain"])
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    pipeline(args.directory, args.group)
