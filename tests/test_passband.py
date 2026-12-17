"""Compare passband and amplitude-preserving envelope results with known spectral and power levels."""

import numpy as np
import pytest
from scipy import signal  # pyrefly: ignore[untyped-import]

from examples.downconversion import change_reference_carrier, downconvert


def test_reference_carrier_and_delay():
    """DSP-UNIT-005, DSP-BB-001, DSP-BB-002, DSP-BB-003, DSP-BB-004, DSP-BB-005, DSP-PWR-002."""
    rate, fc, delay = 64, 12, 3
    t = np.arange(rate) / rate
    x_b = np.exp(2j * np.pi * 2 * t) + 0.5j * np.exp(-2j * np.pi * 3 * t)
    angle = 2 * np.pi * fc * t
    x_p = x_b.real * np.cos(angle) - x_b.imag * np.sin(angle)
    x_a = signal.hilbert(x_p)
    np.testing.assert_allclose(x_a, x_b * np.exp(1j * angle), atol=1e-14)
    assert np.mean(x_b.real**2 + x_b.imag**2) == pytest.approx(1.25)
    assert np.mean(x_p**2) == pytest.approx(0.625)

    y_p = np.roll(x_p, delay)
    y_b = signal.hilbert(y_p) * np.exp(-1j * angle)
    rotation = np.exp(-2j * np.pi * fc * delay / rate)
    np.testing.assert_allclose(y_b, np.roll(x_b, delay) * rotation, atol=1e-14)


def test_higher_reference_carrier():
    """DSP-BB-007. Raising the reference carrier by 1 Hz gives one clockwise turn per second."""
    t = np.arange(5) / 4
    rotated = change_reference_carrier(1, t, delta_f=1, phi_0=0)
    np.testing.assert_allclose(rotated, [1, -1j, -1, 1j, 1], atol=1e-14)


@pytest.mark.parametrize(("delta_f", "phi_0"), [(3, 0.125), (-3, -0.125)])
def test_delayed_signal_at_another_reference_carrier(delta_f, phi_0):
    """DSP-BB-005, DSP-BB-007. Compare a delayed envelope with direct mixing at observation time."""
    rate, fc, delay = 64, 12, 3
    t = np.arange(rate) / rate
    tau = delay / rate
    x_b = np.exp(2j * np.pi * 2 * t) + 0.5j * np.exp(-2j * np.pi * 3 * t)
    delayed = np.roll(x_b, delay) * np.exp(-2j * np.pi * fc * tau)

    # Generate the two real passband tones independently at their delayed times.
    y_p = np.cos(2 * np.pi * 14 * (t - tau)) - 0.5 * np.sin(2 * np.pi * 9 * (t - tau))
    receiver = np.exp(2j * np.pi * ((fc + delta_f) * t + phi_0))
    expected = signal.hilbert(y_p) * receiver.conj()
    np.testing.assert_allclose(change_reference_carrier(delayed, t, delta_f, phi_0), expected, atol=3e-14)


@pytest.mark.parametrize("phi_0", [0, 0.25])
def test_equivalent_baseband_filter(phi_0):
    """DSP-BB-003, DSP-BB-006, DSP-BB-007. A shared phase offset cancels in the filter gain."""
    rate, fc = 64, 12
    t = np.arange(rate) / rate
    carrier = np.exp(2j * np.pi * fc * t)
    lower = np.exp(-2j * np.pi * 3 * t)
    upper = np.exp(2j * np.pi * 2 * t)
    x_p = ((lower + upper) * carrier).real
    h_b = (2 * lower + 1j * upper) / rate
    h_p = (h_b * carrier).real

    # Take one steady-state period of the real filter output.
    y_p = np.convolve(np.tile(x_p, 2), h_p)[rate : 2 * rate]
    y_b = change_reference_carrier(signal.hilbert(y_p) * carrier.conj(), t, 0, phi_0)
    # Only the input and output share the offset. The impulse uses zero initial phase.
    impulse_envelope = signal.hilbert(h_p) * carrier.conj()
    h_eq = np.fft.fft(impulse_envelope)[[-3, 2]] / 2
    np.testing.assert_allclose(h_eq, [1, 0.5j])
    np.testing.assert_allclose(h_eq, np.fft.fft(h_p)[fc + np.array([-3, 2])])
    receiver = np.exp(2j * np.pi * (fc * t + phi_0))
    x_b = signal.hilbert(x_p) * receiver.conj()
    np.testing.assert_allclose(np.fft.fft(y_b)[[-3, 2]], h_eq * np.fft.fft(x_b)[[-3, 2]])
    expected = (h_eq[0] * lower + h_eq[1] * upper) * np.exp(-2j * np.pi * phi_0)
    np.testing.assert_allclose(y_b, expected, atol=1e-14)


def test_graphion_downconversion():
    """DSP-BB-001, DSP-BB-003, DSP-BB-007. Correct the gain before changing the reference carrier."""
    filtered, recovered = downconvert(0.6 + 0.8j)
    np.testing.assert_allclose(filtered, np.full(8, 0.3 + 0.4j))
    np.testing.assert_allclose(recovered, np.full(8, 0.6 + 0.8j))
    rotated = change_reference_carrier(recovered, 0, delta_f=0, phi_0=0.25)
    np.testing.assert_allclose(rotated, np.full(8, 0.8 - 0.6j))


def test_passband_noise():
    """DSP-FREQ-002, DSP-NOISE-001. Integrate exact band powers using 1 Hz bins."""
    rate, fc, width, n0 = 256, 64, 33, 0.25
    offsets = np.arange(width) - width // 2
    band = fc + offsets
    # Equally likely circular shifts make distinct spectral bins uncorrelated.
    shifts = np.arange(rate)
    spectrum = np.zeros((rate, rate), dtype=complex)
    spectrum[:, band] = np.exp(-2j * np.pi * np.outer(shifts, band) / rate) * np.sqrt(n0 / 2)
    spectrum[:, -band] = spectrum[:, band].conj()
    x_p = np.fft.ifft(spectrum, norm="forward").real
    x_b = signal.hilbert(x_p) * np.exp(-2j * np.pi * fc * np.arange(rate) / rate)
    assert np.mean(x_p**2) == pytest.approx(n0 * width)
    for samples, density in [(x_b, 2 * n0), (x_b.real, n0), (x_b.imag, n0)]:
        psd = np.mean(np.abs(np.fft.fft(samples, norm="forward")) ** 2, axis=0)
        np.testing.assert_allclose(psd[offsets], density)
        assert np.mean(np.abs(samples) ** 2) == pytest.approx(density * width)


@pytest.mark.parametrize("samples_per_symbol", [4, 8])
def test_symbol_energy_and_sample_snr(samples_per_symbol):
    """DSP-NOISE-002, DSP-NOISE-003, DSP-NOISE-004. Two information bits per symbol."""
    rate, n0 = 8_000, 1e-5
    # Four equally probable outcomes of a proper, independent noise sample.
    points = np.array([1 + 1j, 1 - 1j, -1 + 1j, -1 - 1j])
    noise = points * np.sqrt(n0 * rate)
    assert noise.mean() == pytest.approx(0)
    assert np.mean(noise**2) == pytest.approx(0)
    assert noise.var() == pytest.approx(2 * n0 * rate)
    assert noise.real.var() == pytest.approx(noise.imag.var())

    # Measure each constant symbol over whole carrier periods.
    x_b = points[:, None] / np.sqrt(2)
    x_p = np.real(x_b * 1j ** np.arange(samples_per_symbol))
    es = np.mean(np.sum(x_p**2, axis=1)) / rate
    eb = es / 2
    assert eb == pytest.approx(samples_per_symbol / (4 * rate))
    assert np.mean(np.abs(x_b) ** 2) * samples_per_symbol / rate == pytest.approx(2 * es)
    snr = np.mean(np.abs(x_b) ** 2) / noise.var()
    assert snr == pytest.approx(es / n0 / samples_per_symbol)


def test_analytic_signal_endpoints():
    """DSP-BB-002. The Hilbert transform vanishes at DC and the Nyquist frequency."""
    x = 3 + 2.0 * np.array([1, -1] * 4)
    np.testing.assert_allclose(signal.hilbert(x), x, atol=1e-14)
