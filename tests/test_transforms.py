"""Check scale, sign and frequency axes against signals with known spectra."""

import numpy as np
import pytest
from scipy import signal  # pyrefly: ignore[untyped-import]


@pytest.mark.parametrize("length", [7, 8])
def test_sampled_phasor(length):
    """DSP-UNIT-001, DSP-UNIT-002, DSP-UNIT-003, DSP-UNIT-004, DSP-FREQ-001."""
    rate = 8_000
    t = np.arange(length) / rate
    x = np.exp(2j * np.pi * 1_000 * t)
    np.testing.assert_allclose(x[2], 1j, atol=1e-15)
    np.testing.assert_allclose(np.angle(x[1:] / x[:-1]) / (2 * np.pi), 0.125)
    np.testing.assert_allclose(np.exp(2j * np.pi * 9_000 * t), x, atol=1e-14)

    native = np.fft.fftfreq(length)
    np.testing.assert_allclose(native % 1, np.arange(length) / length)
    centered = np.fft.fftshift(native)
    np.testing.assert_allclose(centered, (np.arange(length) - length // 2) / length)
    assert np.count_nonzero(centered == -0.5) == int(length % 2 == 0)


def test_continuous_transform():
    """DSP-XFRM-001, DSP-PWR-001. A modulated Gaussian has a shifted Gaussian spectrum."""
    t = np.linspace(-5, 5, 401)
    f = np.linspace(-5, 5, 401)
    x = np.exp(-np.pi * t**2 + 2j * np.pi * t)
    spectrum = np.exp(-np.pi * (f - 1) ** 2)
    kernel = np.exp(-2j * np.pi * np.outer(f, t))
    np.testing.assert_allclose(np.trapezoid(kernel * x, t), spectrum, atol=1e-13)
    np.testing.assert_allclose(np.trapezoid(kernel.conj().T * spectrum, f), x, atol=1e-13)
    assert np.sum(np.abs(x) ** 2) * (t[1] - t[0]) == pytest.approx(1 / np.sqrt(2))


def test_dtft():
    """DSP-XFRM-002. Evaluate a finite sequence off the DFT grid and integrate one period."""
    x = np.array([1, 0, -1j])
    n = np.arange(len(x))
    nu = np.linspace(-0.37, 0.63, 129)
    kernel = np.exp(-2j * np.pi * np.outer(nu, n))
    spectrum = 1 - 1j * np.exp(-4j * np.pi * nu)
    np.testing.assert_allclose(kernel @ x, spectrum, atol=1e-14)
    np.testing.assert_allclose(np.trapezoid(kernel.conj().T * spectrum, nu), x, atol=1e-14)


def test_dft_and_fourier_series():
    """DSP-XFRM-003, DSP-XFRM-004. The Fourier series uses period averages."""
    n = np.arange(12)
    x = 2j * np.exp(2j * np.pi * 3 * n / n.size)
    coefficients = np.zeros(n.size, dtype=complex)
    coefficients[3] = 2j
    np.testing.assert_allclose(np.fft.fft(x), n.size * coefficients, atol=4e-14)
    np.testing.assert_allclose(np.fft.ifft(n.size * coefficients), x, atol=1e-14)
    basis = np.exp(2j * np.pi * np.outer(n, n) / n.size)
    np.testing.assert_allclose(basis @ coefficients, x, atol=1e-14)
    np.testing.assert_allclose(basis.conj().T @ x / n.size, coefficients, atol=1e-14)

    period = 0.02
    t = np.linspace(0, period, 257)
    carrier = np.exp(2j * np.pi * t / period)
    waveform = np.sin(2 * np.pi * t / period)
    c1 = np.trapezoid(waveform * carrier.conj(), t) / period
    assert c1 == pytest.approx(-0.5j)
    np.testing.assert_allclose(2 * np.real(c1 * carrier), waveform, atol=1e-14)


@pytest.mark.parametrize(("length", "energy"), [(2, 5), (3, 7), (8, 7)])
def test_dft_energy(length, energy):
    """DSP-XFRM-003, DSP-PWR-001. Truncation drops energy while zero padding preserves it."""
    spectrum = np.fft.fft([1, 2j, 1 - 1j], n=length)
    assert np.sum(np.abs(spectrum) ** 2) / length == pytest.approx(energy)


def test_density_and_noise_bandwidth():
    """DSP-FREQ-003, DSP-PWR-003. Integrate PSD in Hz and cycles/sample."""
    rate = 8_000
    x = np.arange(16, dtype=float) - 5
    _, per_hz = signal.periodogram(x, fs=rate, detrend=False, return_onesided=False)
    _, one_sided = signal.periodogram(x, fs=rate, detrend=False)
    per_cycle = np.abs(np.fft.fft(x)) ** 2 / x.size
    np.testing.assert_allclose(per_hz, per_cycle / rate)
    np.testing.assert_allclose(one_sided[1:-1], 2 * per_hz[1 : x.size // 2])
    np.testing.assert_allclose(one_sided[[0, -1]], per_hz[[0, x.size // 2]])
    assert per_hz.sum() * rate / x.size == pytest.approx(np.mean(x**2))

    # Over one Nyquist interval, a unity-gain boxcar has equivalent noise bandwidth fs / length.
    response = np.fft.fft(np.ones(8) / 8, 128)
    assert np.mean(np.abs(response) ** 2) * rate == pytest.approx(1_000)


def test_phase_noise_density():
    """DSP-UNIT-001, DSP-PWR-003. Convert a phase fluctuation measured in 1 Hz bins."""
    rate = 64
    theta = 0.02 * np.cos(2 * np.pi * 5 * np.arange(rate) / rate)
    _, radians = signal.periodogram(theta, fs=rate)
    _, cycles = signal.periodogram(theta / (2 * np.pi), fs=rate, return_onesided=False)
    level = 10 ** (-40 / 10)  # -40 dBc/Hz in linear units
    assert radians[5] == pytest.approx(2 * level)
    np.testing.assert_allclose(cycles[[5, -5]], radians[5] / (8 * np.pi**2))
