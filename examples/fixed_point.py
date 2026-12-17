"""Compare dB re 1 with dBFS, then rounding rules and phase words."""

from math import log10

from chainfix import CFixb, Fixb, Math, Ufixb

BITS = 16
FRACTIONAL = 14
STEP = 2.0**-FRACTIONAL
FULL_SCALE = 2 ** (BITS - 1) * STEP


def unity():
    """Store a unit sample and report its power against two reference powers."""
    policy = Math(rounding="nearest_even", overflow="raise")
    sample = CFixb(1, wordlength=BITS, precision=FRACTIONAL, math=policy)
    power = float(sample.mag2())
    return sample.real.int, 10 * log10(power), 10 * log10(power / FULL_SCALE**2)


def quantize(value, rounding):
    """Return the stored integer under the selected rounding rule."""
    policy = Math(rounding=rounding, overflow="raise")
    return Fixb(value, wordlength=BITS, precision=FRACTIONAL, math=policy).int


def phase_words(cycles):
    """Encode one cycle in eight bits and read the same bits both ways."""
    policy = Math(rounding="nearest_even", overflow="wrap")
    unsigned = Ufixb(cycles, wordlength=8, precision=8, math=policy)
    signed = Fixb(cycles, wordlength=8, precision=8, math=policy)
    return unsigned, signed


if __name__ == "__main__":
    code, db, dbfs = unity()
    print(f"Unity                       stored integer {code}, {db:g} dB re 1, {dbfs:.2f} dBFS")
    for rule in ("nearest_even", "floor", "zero"):
        print(f"-1.25 quantization steps    {rule:12}  stored integer {quantize(-1.25 * STEP, rule)}")
    u, s = phase_words(0.75)
    print(f"Phase word 0x{u.int:02X}             {float(u):g} unsigned, {float(s):g} signed (cycles)")
