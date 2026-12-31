import numpy as np
from field_map import wave, design, array_points, peak_to_peak


def test_waves_do_not_overlap():
    """On a full grid of a sphere, two different waves have a zero product."""
    z, w = np.polynomial.legendre.leggauss(20)
    phi = np.arange(40) * 2 * np.pi / 40
    zz, pp = np.meshgrid(z, phi); ww = np.tile(w, 40) / 40
    D = design(zz.ravel(), pp.ravel(), 6)
    G = D.T @ (D * ww[:, None])
    assert np.allclose(G - np.diag(np.diag(G)), 0, atol=1e-12)


def test_twelve_positions_cannot_see_a_defect_with_twelve_bumps():
    z, p = array_points(24, 12)
    ring = 5 * wave(12, 12, z, p)
    assert max(peak_to_peak(ring[z == h]) for h in set(z)) < 1e-9
    z, p = array_points(24, 24)
    assert max(peak_to_peak((5 * wave(12, 12, z, p))[z == h]) for h in set(z)) > 5


def test_more_points_never_show_less_on_nested_angles():
    c = np.random.default_rng(0).normal(0, 1, 14 * 16)
    seen = [peak_to_peak(design(*array_points(24, a), 14) @ c) for a in (6, 12, 24)]
    assert seen[0] <= seen[1] <= seen[2]
