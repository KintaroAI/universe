"""Dimensionless static factors shared by the clock, ray and orbit tests."""

import math

import mpmath as mp


BRANCHES = ("conformal", "clock", "reciprocal", "schwarzschild")
LIGHT = 299792458
SOLAR = 1.3271244e20
RADIUS = 6.957e8
CALIBRATED = .00124339240469


def factors(name, w, lib=mp):
    if name == "reciprocal":
        return lib.exp(-w), lib.exp(w)
    if name == "schwarzschild":
        return (1-w/2)/(1+w/2), (1+w/2)**2
    if name == "clock":
        return (1-w/2)**2, 1
    if name == "conformal":
        return 1-w, 1-w
    raise ValueError(name)


def slopes(name, w):
    """Derivatives of log A, log B in inverse radius w."""
    if name == "reciprocal":
        return -1, 1
    if name == "schwarzschild":
        return -4/(4-w*w), 2/(2+w)
    if name == "clock":
        return -2/(2-w), 0
    if name == "conformal":
        return -1/(1-w), -1/(1-w)
    raise ValueError(name)


def log_index_change(name, w, dw, lib=mp):
    if name == "conformal":
        return 0
    if name == "clock":
        return -2*lib.log1p(-dw/(2-w))
    if name == "reciprocal":
        return 2*dw
    if name == "schwarzschild":
        return 3*lib.log1p(dw/(2+w))-lib.log1p(-dw/(2-w))
    raise ValueError(name)


def index_float(name, w):
    A, B = factors(name, w, math)
    return B/A
