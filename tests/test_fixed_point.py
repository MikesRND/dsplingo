"""Check reference powers, representable limits, quantization and phase encoding."""

import numpy as np
import pytest
from chainfix import FixedPointOverflowError

from dsplingo import wrap
from examples.fixed_point import STEP, phase_words, quantize, unity


def test_full_scale_reference():
    """DSP-PWR-004, DSP-PWR-005. Compare power with unit full-scale amplitude."""
    tone = 1j ** np.arange(8)
    assert 10 * np.log10(np.mean(np.abs(tone) ** 2)) == pytest.approx(0)
    assert 10 * np.log10(np.mean(tone.real**2)) == pytest.approx(-3.0103)
    assert 10 * np.log10(abs(-1 - 1j) ** 2) == pytest.approx(3.0103)


def test_exact_unity_and_limits():
    """DSP-FIXED-001, DSP-FIXED-002, DSP-FIXED-003. Signed 16 bits with 14 fractional bits."""
    assert STEP == 1 / 16_384
    assert unity() == pytest.approx((16_384, 0, -6.0206))
    assert quantize(-2, "nearest_even") == -32_768
    assert quantize(2 - STEP, "nearest_even") == 32_767
    with pytest.raises(FixedPointOverflowError):
        quantize(2, "nearest_even")


def test_rounding():
    """DSP-FIXED-004. Include ties on both sides of zero."""
    codes = np.array([-1.5, -1.25, -0.5, 0.5, 1.25, 1.5])
    for rule, rounding in [("floor", np.floor), ("zero", np.trunc), ("nearest_even", np.rint)]:
        actual = [quantize(float(code * STEP), rule) for code in codes]
        np.testing.assert_array_equal(actual, rounding(codes))


def test_uniform_error():
    """DSP-FIXED-005. Sample a uniform input at midpoints across one step."""
    count = 4096
    x = (np.arange(count) + 0.5) * STEP / count
    nearest = np.rint(x / STEP) * STEP - x
    floor = np.floor(x / STEP) * STEP - x
    assert nearest.mean() == pytest.approx(0)
    assert nearest.var() / STEP**2 == pytest.approx(1 / 12)
    assert floor.mean() == pytest.approx(-STEP / 2)


def test_phase_word():
    """DSP-FIXED-006. The bit pattern is invariant under signed reinterpretation."""
    for code in range(256):
        cycles = code / 256
        unsigned, signed = phase_words(cycles)
        assert unsigned.int == signed.int % 256 == code
        assert float(unsigned) == cycles
        assert float(signed) == wrap(cycles, -0.5)


def test_rotation_margin():
    """DSP-FIXED-007. A sample inside both I/Q component limits can rotate beyond them."""
    x = 0.9 + 0.9j
    rotated = x * np.exp(-2j * np.pi * 0.125)
    assert max(abs(x.real), abs(x.imag)) < 1
    assert rotated == pytest.approx(0.9 * np.sqrt(2))
    assert rotated.real > 1
