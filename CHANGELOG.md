# DSPlingo change history

## v0.2.0 (unreleased)

The reference now has 42 conventions and 49 defined terms.

- [DSP-BB-007](dsplingo.md#dsp-bb-007) defines carrier frequency and phase
  offsets on a common time axis and shows how to change the carrier reference
  for the same signal or a delayed copy.
- [DSP-BB-001](dsplingo.md#dsp-bb-001) and [DSP-BB-003](dsplingo.md#dsp-bb-003)
  make the default zero initial phase explicit. [DSP-BB-006](dsplingo.md#dsp-bb-006)
  specifies zero carrier phase at the impulse when forming the impulse response
  envelope, even when the input and output share another initial phase.
- [DSP-UNIT-001](dsplingo.md#dsp-unit-001) distinguishes instantaneous frequency
  from the derivative of phase relative to a carrier. [DSP-PHASE-001](dsplingo.md#dsp-phase-001)
  defines phase extraction on a chosen interval and explains unwrapped phase.
- [DSP-DELAY-002](dsplingo.md#dsp-delay-002) requires a reference frequency
  and unwrapped phase for phase delay and explains why group delay is
  independent of that choice.
- [DSP-FREQ-002](dsplingo.md#dsp-freq-002) defines spectral support.
  [DSP-XFRM-001](dsplingo.md#dsp-xfrm-001) defines impulse response, and
  [DSP-XFRM-002](dsplingo.md#dsp-xfrm-002) clarifies how to label transforms
  when comparing continuous and discrete time.

## v0.1.0

First release, with 41 [conventions](dsplingo.md#convention-index) and
40 [defined terms](dsplingo.md#defined-terms).
