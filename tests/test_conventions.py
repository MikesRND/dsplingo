"""Numerical checks use independent signals and known results."""

import numpy as np
import pytest
from scipy import signal  # pyrefly: ignore[untyped-import]

from dsplingo import peak, wrap
from examples.delay_correlation import FRAME, delayed, measure


@pytest.mark.parametrize("phase", [-1.5, -0.5, 0.5, 1.5])
def test_wrapped_half_cycle(phase: float) -> None:
    """DSP-PHASE-001. Both half-cycle ties have the same representation."""
    assert wrap(phase, -0.5) == -0.5
    assert wrap(phase, 0) == 0.5
    assert wrap(phase - 1e-6, -0.5) == pytest.approx(0.5 - 1e-6)
    assert wrap(phase + 1e-6, -0.5) == pytest.approx(-0.5 + 1e-6)


@pytest.mark.parametrize("dtype", [np.float32, np.float64])
def test_wrap_rounding_at_boundaries(dtype):
    """DSP-PHASE-001. Keep interior samples exact and exclude the upper endpoint."""
    # A full cycle can produce a tiny negative phase after taking the angle.
    residual = dtype(-4e-17)
    assert wrap(residual, 0) == 0
    assert wrap(residual, -0.5) == residual
    for start in (0, -0.5):
        stop = dtype(start + 1)
        last = np.nextafter(stop, dtype(start))
        assert wrap(last, start) == last
        samples = np.array([start, last, stop, residual], dtype=dtype)
        expected = np.array([start, last, start, residual if start else 0], dtype=dtype)
        np.testing.assert_array_equal(wrap(samples, start), expected, strict=True)


def test_phase_and_group_delay() -> None:
    """DSP-DELAY-001, DSP-DELAY-002. A delayed impulse has a linear phase response."""
    impulse = np.zeros(64)
    impulse[2] = 1
    f = np.fft.rfftfreq(impulse.size, d=1 / 8000)
    phase = np.unwrap(np.angle(np.fft.rfft(impulse))) / (2 * np.pi)
    assert phase[f == 1000].item() == pytest.approx(-0.25)
    np.testing.assert_allclose(-phase[1:] / f[1:], 250e-6)
    np.testing.assert_allclose(-np.diff(phase) / np.diff(f), 250e-6)


def test_linear_convolution_and_cross_spectrum() -> None:
    """DSP-CONV-001, DSP-CORR-001, DSP-CORR-002. Recover signed lags from an FFT."""
    x = np.array([1, 1 + 2j, -1j])
    y = 1j * np.pad(x, (2, 0))
    length = x.size + y.size - 1
    correlation = np.convolve(y, x[::-1].conj())
    np.testing.assert_allclose(correlation, signal.correlate(y, x, mode="full"))
    assert peak(y, x) == (2, 7j)
    assert peak(x, y) == (-2, -7j)

    # A full correlation sum starts at lag 1 - len(x). The DFT starts at zero.
    product = np.fft.fft(y, length) * np.fft.fft(x, length).conj()
    np.testing.assert_allclose(np.roll(np.fft.ifft(product), x.size - 1), correlation, atol=1e-13)


def test_stationary_correlation() -> None:
    """DSP-CORR-003. Average over four equally likely initial phases."""
    x = np.array([1, 1j, -1, -1j])[:, None] * (1j ** np.arange(8))
    y = np.roll(x, 1, axis=1)
    np.testing.assert_allclose(np.mean(y * x.conj(), axis=0), -1j)
    np.testing.assert_allclose(np.mean(y[:, 1:] * x[:, :-1].conj(), axis=0), 1)


def test_graphion_example() -> None:
    """DSP-PHASE-001, DSP-DELAY-001, DSP-CORR-001. Verify the two-frame example."""
    phase, original, rotated = measure()
    assert wrap(phase, -0.5) == pytest.approx(-0.25)
    assert wrap(phase, 0) == pytest.approx(0.75)
    assert original == (2, 7)
    assert rotated == (2, 7j)


@pytest.mark.parametrize("dtype", [np.float32, np.float64, np.complex64, np.complex128])
def test_delay_across_frames(dtype):
    """DSP-DELAY-001, DSP-CORR-001. The lag is independent of the sample format."""
    x = np.zeros(2 * FRAME, dtype=dtype)
    x[FRAME - 1] = 3
    y = delayed(x)
    assert y.dtype == x.dtype
    np.testing.assert_array_equal(y, np.pad(x[:-2], (2, 0)))
    assert peak(y, x) == (2, 9)
