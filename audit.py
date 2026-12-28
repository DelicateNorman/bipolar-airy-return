"""Independent tests: symbolic spin identities, full exponentials and continuum returns."""

import numpy as np
import mpmath as mp
import sympy as s
from scipy.integrate import quad
from scipy.special import loggamma
from echo import certificate, modes, survival, arb, ctx


def exact(n):
    H = s.zeros(n + 1)
    j = s.Rational(n, 2)
    for k in range(n + 1):
        a = k - j
        H[k, k] = -2 * a - 2 * a * a / n - j
        if k < n:
            H[k, k + 1] = H[k + 1, k] = (j * (j + 1) - a * (a + 1)) / n
    K = s.diag(*range(n + 1))
    X = K / n
    V = s.I * (H * X - X * H)
    acc = s.I * (H * V - V * H)
    assert (
        acc
        == 4 * X - 12 * X * X + (2 * s.eye(n + 1) - 4 * X) / n - 2 * (X * H + H * X) / n
    )
    A = H + 2 * n * X * X
    assert V * V + A * A / n**2 == s.diag(
        *[
            2 * (H[k, k - 1] ** 2 if k else s.S.Zero) / n**2
            + 2 * (H[k, k + 1] ** 2 if k < n else s.S.Zero) / n**2
            for k in range(n + 1)
        ]
    )
    return H


def small():
    mp.mp.dps = 60
    for n in (1, 2, 7, 16, 32):
        H = exact(n)
        cert = certificate(n, *modes(n, 4 * n + 2))
        H = mp.matrix([[mp.mpf(str(t)) for t in row] for row in H.tolist()])
        L = mp.log(8 * n)
        for t in (L, 2 * L, 5 * L + mp.euler):
            p = abs(mp.expm(-1j * t * H)[0, 0]) ** 2
            q = survival(cert, arb(str(t)), arb("1e-8"))
            assert q.contains(arb(str(p))), (n, q, p)
        print(n, "identities and three full exponentials agree", flush=True)


def continuum():
    for j in [1, 2, 3]:

        def real(E):
            phase = -np.log(2) * E - 2 * loggamma((1 + 1j * E) / 2).imag
            return np.cos(j * phase) / np.cosh(np.pi * E / 2)

        ans = quad(real, 0, 35, epsabs=1e-13, epsrel=1e-13, limit=200)[0]
        alt = mp.quad(
            lambda x: (
                2 ** (-1j * x) * mp.gamma((1 - 1j * x) / 2) / mp.gamma((1 + 1j * x) / 2)
            )
            ** j
            / mp.cosh(mp.pi * x / 2),
            [0, 1, 2, 4, 8, 16, 32],
        ).real
        assert abs(ans - alt) < 1e-12
        if j == 1:
            assert abs(alt - 2 * mp.besselk(0, 1)) < 1e-19
        print("fixed model", j, mp.nstr(alt**2, 16), flush=True)


def rejects():
    n = 128
    e, v = modes(n, 26)
    i = np.argmax(abs(v[0]))
    bad_e = e.copy()
    bad_e[i] += 0.01
    bad_v = v.copy()
    bad_v[1, i] += 0.01
    for E, V in [(np.delete(e, i), np.delete(v, i, axis=1)), (bad_e, v), (e, bad_v)]:
        try:
            survival(certificate(n, E, V), arb(18), arb("1e-6"))
        except ValueError as err:
            print("rejected", err)
        else:
            raise AssertionError("corruption admitted")


if __name__ == "__main__":
    ctx.prec = 168
    small()
    continuum()
    rejects()
