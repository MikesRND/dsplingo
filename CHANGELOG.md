# DSPlingo change history

## Unreleased pilot

- Set units, sampling notation, phasor direction, and signal names in
  [DSP-UNIT-001](dsplingo.md#dsp-unit-001) through [DSP-UNIT-005](dsplingo.md#dsp-unit-005).
- Defined frequency axes, aliasing, and bandwidth in
  [DSP-FREQ-001](dsplingo.md#dsp-freq-001) through [DSP-FREQ-003](dsplingo.md#dsp-freq-003).
- Specified signs and scaling for Fourier transforms and series in
  [DSP-XFRM-001](dsplingo.md#dsp-xfrm-001) through [DSP-XFRM-004](dsplingo.md#dsp-xfrm-004).
- Defined phase intervals and the signs of phase shift, phase delay, and group delay
  in [DSP-PHASE-001](dsplingo.md#dsp-phase-001), [DSP-DELAY-001](dsplingo.md#dsp-delay-001), and [DSP-DELAY-002](dsplingo.md#dsp-delay-002).
- Defined linear convolution, lag order, conjugation, and statistical correlation
  in [DSP-CONV-001](dsplingo.md#dsp-conv-001), [DSP-CORR-001](dsplingo.md#dsp-corr-001),
  [DSP-CORR-002](dsplingo.md#dsp-corr-002), and [DSP-CORR-003](dsplingo.md#dsp-corr-003).
- Defined passband and envelope amplitude, downconversion, power, and delay in
  [DSP-BB-001](dsplingo.md#dsp-bb-001) through [DSP-BB-005](dsplingo.md#dsp-bb-005).
- Specified energy, power, spectral density, and decibel references in
  [DSP-PWR-001](dsplingo.md#dsp-pwr-001) through [DSP-PWR-005](dsplingo.md#dsp-pwr-005).
- Related noise densities, complex variance, symbol and bit energy, and SNR in
  [DSP-NOISE-001](dsplingo.md#dsp-noise-001) through [DSP-NOISE-004](dsplingo.md#dsp-noise-004).
- Defined fixed-point scaling, arithmetic policies, quantization error, phase words,
  and rotation limits in [DSP-FIXED-001](dsplingo.md#dsp-fixed-001) through [DSP-FIXED-007](dsplingo.md#dsp-fixed-007).
- Corrected the source for [DSP-DELAY-002](dsplingo.md#dsp-delay-002)
  and fixed rounding in `wrap` at the interval boundaries in
  [DSP-PHASE-001](dsplingo.md#dsp-phase-001).
- Clarified in [DSP-PWR-005](dsplingo.md#dsp-pwr-005) that real and complex signals
  share one full-scale reference, and added the level with I and Q both at full scale.
  The meaning is unchanged.
- Specified the Nyquist component of a sampled analytic signal in [DSP-BB-002](dsplingo.md#dsp-bb-002).
- Added a [conversion](dsplingo.md#conversions) for cross-correlation that shifts the second signal,
  related to [DSP-CORR-003](dsplingo.md#dsp-corr-003).
- Renamed Sources to [References](dsplingo.md#references) and limited it to textbooks and journal papers.
- Defined the equivalent baseband filter and its gain in [DSP-BB-006](dsplingo.md#dsp-bb-006).
- Stated Parseval’s relation in [DSP-PWR-001](dsplingo.md#dsp-pwr-001) using
  the DFT normalization from [DSP-XFRM-003](dsplingo.md#dsp-xfrm-003).
- Organized [Conversions](dsplingo.md#conversions) by quantity and added the phase-noise
  conversion for [DSP-UNIT-001](dsplingo.md#dsp-unit-001) and [DSP-PWR-003](dsplingo.md#dsp-pwr-003).
- Numbered the nine main sections. Permanent convention links are unchanged.
- Fixed GitHub math spacing and inequality markup in
  [DSP-XFRM-001](dsplingo.md#dsp-xfrm-001) through [DSP-XFRM-002](dsplingo.md#dsp-xfrm-002),
  [DSP-BB-001](dsplingo.md#dsp-bb-001) through [DSP-BB-004](dsplingo.md#dsp-bb-004),
  [DSP-PWR-001](dsplingo.md#dsp-pwr-001), [DSP-FIXED-001](dsplingo.md#dsp-fixed-001),
  and the [conversion table](dsplingo.md#conversions).
