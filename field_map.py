"""How many angles does a magnetic field map need?

The field of an MRI magnet, on a sphere, is a sum of smooth waves (spherical harmonics). A half-circle of probes
turns around the axis and stops at N angles. This file builds invented magnets, reads them like such an array would,
and compares the uniformity read with the true one.
"""
import numpy as np
from scipy.special import lpmv, gammaln


def wave(n, m, z, phi):
    """Real spherical harmonic with a maximum close to 1. m > 0 is a cosine, m < 0 a sine around the axis."""
    k = abs(m)
    size = np.exp(0.5 * (gammaln(n - k + 1) - gammaln(n + k + 1))) * (np.sqrt(2) if k else 1)
    return size * lpmv(k, n, z) * (np.cos(k * phi) if m >= 0 else np.sin(k * phi))


def design(z, phi, degree):
    return np.column_stack([wave(n, m, z, phi) for n in range(1, degree + 1) for m in range(-n, n + 1)])


def array_points(probes, angles):
    """Probes on a half circle (Gauss positions), turned to equally spaced angles."""
    z = np.polynomial.legendre.leggauss(probes)[0]
    phi = np.arange(angles) * 2 * np.pi / angles
    zz, pp = np.meshgrid(z, phi)
    return zz.ravel(), pp.ravel()


def magnet(rng, degree, low, ratio):
    """Invented defects, in ppm. low = size of the slow waves (up to degree 4), ratio = how fast the rest fades."""
    c = []
    for n in range(1, degree + 1):
        size = low if n <= 4 else 12 * ratio ** (n - 4)
        c += list(rng.normal(0, size, 2 * n + 1) / np.sqrt(2 * n + 1))
    return np.array(c)


def peak_to_peak(v):
    return float(v.max() - v.min())
