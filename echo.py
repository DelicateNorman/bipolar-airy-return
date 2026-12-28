"""Finite-size return enclosures from approximate modes. No spectral completeness assumption."""

import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
from flint import ctx, arb, acb


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def modes(n, cut):
    k = np.arange(n + 1, dtype=float)
    return eigh_tridiagonal(
        -2 * k**2 / n,
        (k[:-1] + 1) * (1 - k[:-1] / n),
        select="v",
        select_range=(-cut, cut),
        lapack_driver="stebz",
    )


def certificate(n, E, V):
    need(V.shape == (n + 1, len(E)), "shape")
    start = [arb(0) for k in range(n + 1)]
    start[0] = arb(1)
    total = arb(0)
    spectrum = []
    for lam, col in zip(E, V.T):
        e = arb(float(lam))
        v = [arb(float(x)) for x in col]
        c = v[0]
        s = arb(0)
        for k, x in enumerate(v):
            start[k] -= c * x
            r = (-2 * k * k - n * e) * x
            if k:
                r += k * (n + 1 - k) * v[k - 1]
            if k < n:
                r += (k + 1) * (n - k) * v[k + 1]
            s += r * r
        total += abs(c) * s.abs_upper().sqrt() / n
        spectrum.append((e, c * c))
    rem = sum((x * x for x in start), arb(0)).abs_upper().sqrt()
    need(rem.is_finite() and total.is_finite(), "residuals")
    return rem, total, spectrum


def survival(cert, t, tol):
    initial, res, modes = cert
    err = initial + abs(t) * res
    need(err < tol, "Duhamel budget exceeded")
    a = sum((c * acb(0, -e * t).exp() for e, c in modes), acb(0))
    val = abs(a) + arb(0, err.abs_upper())
    return val**2


def sample(n):
    logn = arb(n).log()
    m = int(logn.floor().unique_fmpz())
    L = arb(8 * n).log()
    b = arb.const_euler() + arb(2).log()
    d = (7 * arb(3).zeta() / 4).root(3)
    scale = arb(m).root(3)
    spec = certificate(n, *modes(n, 26))
    print("n,m", n, m, "modes", len(spec[-1]), "errors", spec[0].str(5), spec[1].str(5))
    for u in [-1, 0, 1]:
        t = m * (L + b) + scale * d * u
        v = survival(spec, t, arb("2e-7")) * scale**2
        print(
            "s",
            u,
            "scaled",
            v.str(9),
            "proposed limit",
            ((arb.pi() * arb(u).airy_ai() / d) ** 2).str(10),
        )
    for j in [1, 2]:
        print("fixed", j, survival(spec, j * L, arb("2e-7")).str(10))


if __name__ == "__main__":
    ctx.prec = 120
    for v in sys.argv[1:] or [128, 512, 2048]:
        n = int(v)
        need(n >= 3, "n must be at least three")
        sample(n)
