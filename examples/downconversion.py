"""Recover the complex amplitude of a real tone at one quarter of the sample rate."""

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

    # At this carrier the image alternates sign. Each pair cancels it exactly.
    lowpass = FirDecimate(taps=np.array([0.5, 0.5]), factor=2, phase=1)
    lowpass.setup(Ctx(rate=RATE, n=len(t), channels=1, dtype=mixed.dtype))
    lowpass.x = mixed[None, :]
    filtered = lowpass.run()[0]
    return filtered, 2 * filtered


if __name__ == "__main__":
    original = 0.6 + 0.8j
    filtered, recovered = downconvert(original)
    print(f"Original envelope    {original:g}")
    print(f"After filtering      {filtered[0]:g}")
    print(f"After gain of 2      {recovered[0]:g}")
