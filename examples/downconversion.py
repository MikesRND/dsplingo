"""Recover a real tone's envelope and change its reference carrier."""

import numpy as np
from graphion import Ctx
from graphion.dsp.blocks import FirDecimate

RATE = 8_000
CARRIER = RATE / 4


def downconvert(envelope):
    """Return filtered samples before and after correcting the real-input gain."""
    t = np.arange(16) / RATE
    carrier = np.exp(2j * np.pi * CARRIER * t)
    passband = np.real(envelope * carrier)
    mixed = passband * carrier.conj()

    # At this carrier frequency the image alternates sign. Each pair cancels it exactly.
    lowpass = FirDecimate(taps=np.array([0.5, 0.5]), factor=2, phase=1)
    lowpass.setup(Ctx(rate=RATE, n=len(t), channels=1, dtype=mixed.dtype))
    lowpass.x = mixed[None, :]
    filtered = lowpass.run()[0]
    return filtered, 2 * filtered


def change_reference_carrier(envelope, t, delta_f: float, phi_0: float):
    """Rotate at t seconds using offsets in Hz and cycles, each measured as new minus original."""
    return envelope * np.exp(-2j * np.pi * (delta_f * t + phi_0))


if __name__ == "__main__":
    original = 0.6 + 0.8j
    filtered, recovered = downconvert(original)
    print(f"Original x_b         {original:g}")
    print(f"After filtering      {filtered[0]:g}")
    print(f"Recovered x_b        {recovered[0]:g}")

    # The original envelope is constant. A higher reference carrier adds clockwise rotation.
    times = np.array([0, 0.25, 0.5, 0.75])
    rotated = change_reference_carrier(recovered[0], times, delta_f=1, phi_0=0)
    for t, value in zip(times, rotated, strict=True):
        print(f"At {t:.2f} s (+1 Hz)    {value:g}")
