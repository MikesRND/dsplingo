"""Measure phase shift and correlation lag for the same two-sample delay."""

import numpy as np
from graphion import Ctx
from graphion.dsp.blocks import SampleDelay

from dsplingo import peak, wrap

RATE = 8_000
FREQUENCY = 1_000
DELAY = 2
FRAME = 32


def phase(z: complex, start: float):
    """Return the phase in cycles in [start, start + 1)."""
    if z == 0:
        raise ValueError("Phase is undefined at zero")
    return wrap(np.arctan2(z.imag, z.real) / (2 * np.pi), start)


def delayed(x):
    """Delay samples across frame boundaries, preserving the sample format."""
    delay = SampleDelay(delay=DELAY)
    delay.setup(Ctx(rate=RATE, n=FRAME, channels=1, dtype=x.dtype))
    y = np.empty_like(x)
    for start in range(0, len(x), FRAME):
        frame = slice(start, start + FRAME)
        delay.x = x[None, frame]
        y[frame] = delay.run()[0]
    return y


def measure():
    """Measure phase shift on a tone and lag on an isolated pulse."""
    tone = np.exp(2j * np.pi * FREQUENCY * np.arange(FRAME) / RATE)
    shifted = delayed(tone)
    shift = phase(shifted[DELAY] / tone[DELAY], -0.5)

    # The delayed pulse crosses a frame boundary.
    x = np.zeros(2 * FRAME, dtype=complex)
    x[FRAME - 3 : FRAME] = [1, 1 + 2j, -1j]
    y = delayed(x)
    return shift, peak(y, x), peak(1j * y, x)


if __name__ == "__main__":
    shift, (lag, value), (rotated_lag, rotated) = measure()
    print(f"Delay at {RATE:,} samples/s     {DELAY} samples ({1e6 * DELAY / RATE:g} µs)")
    print(f"Phase shift at {FREQUENCY:,} Hz     {shift:+.2f} cycles centered, {wrap(shift, 0):.2f} in [0, 1)")
    print(f"Correlation sum peak        {value:g} at lag {lag:+d} samples")
    print(f"After +0.25 cycles on y     {rotated:g} at lag {rotated_lag:+d} samples")
