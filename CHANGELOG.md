# DSPlingo change history

## v0.2.0

The reference now has 42 conventions and 49 defined terms.

- [DSP-BB-007](dsplingo.md#dsp-bb-007) defines carrier frequency offset and
  carrier phase offset on a common time axis and shows how to change the
  reference carrier for the same signal or a delayed copy.
- In [DSP-BB-001](dsplingo.md#dsp-bb-001), “carrier reference” from v0.1.0
  is now “reference carrier” with the same meaning.
  [DSP-BB-005](dsplingo.md#dsp-bb-005) is now titled *Delay at a fixed reference carrier*.
- [DSP-BB-001](dsplingo.md#dsp-bb-001) specifies zero initial phase as the
  default. [DSP-BB-003](dsplingo.md#dsp-bb-003) uses that default for
  downconversion. [DSP-BB-006](dsplingo.md#dsp-bb-006)
  specifies zero carrier phase at the impulse when forming the impulse response
  envelope, even when the input and output share another initial phase.
- [DSP-UNIT-001](dsplingo.md#dsp-unit-001), now titled *Frequency, time, and phase*,
  distinguishes instantaneous frequency from the derivative of phase
  relative to a reference carrier.
- [DSP-PHASE-001](dsplingo.md#dsp-phase-001), now titled *Wrapped and unwrapped phase*,
  defines phase extraction on a chosen interval and explains unwrapped phase.
- [DSP-DELAY-002](dsplingo.md#dsp-delay-002) now requires phase delay reports
  to give a frequency and its unwrapped phase for each band where phase is
  continuous. It explains why adding a cycle leaves group delay unchanged.
- [DSP-FREQ-002](dsplingo.md#dsp-freq-002) defines spectral support.
  [DSP-XFRM-001](dsplingo.md#dsp-xfrm-001) defines impulse response, and
  [DSP-XFRM-002](dsplingo.md#dsp-xfrm-002) clarifies how to label transforms
  when comparing continuous and discrete time.

## v0.1.0

First release, with 41 [conventions](dsplingo.md#convention-index) and
40 [defined terms](dsplingo.md#defined-terms).
