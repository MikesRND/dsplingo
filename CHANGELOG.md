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
- Gave each defined term one meaning and added a [Defined Terms](dsplingo.md#defined-terms) index
  of 40 terms. Wording changed in every section, and no convention changed meaning.
- Changed symbols that had two meanings. The correlation sum is now $r_{yx}$ in [DSP-CORR-001](dsplingo.md#dsp-corr-001),
  and $R_{yx}$ remains the ensemble correlation in [DSP-CORR-003](dsplingo.md#dsp-corr-003). The wrapped phase is $\phi$,
  formerly $q$, in [DSP-PHASE-001](dsplingo.md#dsp-phase-001). The load resistance is $R_L$, formerly $R$, in [DSP-PWR-002](dsplingo.md#dsp-pwr-002).
  Bits per symbol is $K$, formerly $k$, in [DSP-NOISE-003](dsplingo.md#dsp-noise-003).
- Moved the condition for separated bands from [DSP-BB-004](dsplingo.md#dsp-bb-004) to [DSP-FREQ-002](dsplingo.md#dsp-freq-002).
- Defined terms that were used without a definition, including the Nyquist frequency and interval
  in [DSP-FREQ-001](dsplingo.md#dsp-freq-001), frequency response in [DSP-XFRM-001](dsplingo.md#dsp-xfrm-001), carrier reference in [DSP-BB-001](dsplingo.md#dsp-bb-001),
  and passband noise density $N_0$ in [DSP-NOISE-001](dsplingo.md#dsp-noise-001).
- Stated the doubling in the text of [DSP-BB-003](dsplingo.md#dsp-bb-003), the integer delay in [DSP-CORR-001](dsplingo.md#dsp-corr-001),
  averaging before the logarithm in [DSP-PWR-004](dsplingo.md#dsp-pwr-004), and the separated bands and cancelling
  factors of two in [DSP-NOISE-004](dsplingo.md#dsp-noise-004).
- Noted in [References](dsplingo.md#references) that Oppenheim and Schafer use “Nyquist frequency”
  for the highest frequency in the signal.
- Retitled [DSP-NOISE-001](dsplingo.md#dsp-noise-001) and [DSP-FIXED-002](dsplingo.md#dsp-fixed-002). Their links are unchanged.
- Excluded the two indexes from the reference word limit.
