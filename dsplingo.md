# DSPlingo — DSP Semantics and Conventions

**Unreleased pilot** · [Phase and delay](#phase-and-delay) · [Convolution and correlation](#convolution-and-correlation) · [Sources](#sources) · [Convention Index](#convention-index)

Use $f$ in Hz, time and delay in seconds, and phase in cycles.
The reference is $x$ and the observation is $y$.

## Phase and delay

<a name="dsp-phase-001"></a>

### Wrapped phase

To express phase $q$ in the half-open interval $[a,a+1)$, use

$$
\mathrm{wrap}_a(q)=q-\lfloor q-a\rfloor.
$$

State the interval. Prefer $[-1/2,1/2)$ for differences and use $[0,1)$
when convenient for cycle position. A shift of $-0.25$ cycles is the same
rotation as $0.75$ cycles.

<a name="dsp-delay-001"></a>

### Positive delay

A positive delay $\tau$ shifts the observation later. For a component
rotating as $e^{j2\pi ft}$, the unwrapped phase shift is negative at positive frequency.

$$
y(t)=x(t-\tau),\qquad \Delta\phi(f)=-f\tau.
$$

<a name="dsp-delay-002"></a>

### Phase and group delay

Use the unwrapped phase $\phi_H(f)$ of the transfer function in cycles.
Both delays are in seconds.

| Quantity | Value | Condition |
|---|---|---|
| Phase delay | $-\phi_H(f)/f$ | Phase defined and $f\ne 0$ |
| Group delay | $-d\phi_H(f)/df$ | Phase differentiable at $f$ |

## Convolution and correlation

<a name="dsp-conv-001"></a>

### Linear convolution

Convolution is linear unless labeled circular. Zero-extend finite inputs
for full linear convolution. For circular convolution, state the period.

$$
(x\ast h)[n]=\sum_m x[m]h[n-m].
$$

<a name="dsp-corr-001"></a>

### Correlation lag

Put the observation first and conjugate the reference. For an isolated
pulse $x$ and a copy $y$ delayed by $d$ samples, the magnitude of the
full, unnormalized correlation peaks at lag $\ell=d$.

$$
R_{yx}[\ell]=\sum_n y[n+\ell]x^\ast[n].
$$

For the pulse $[1,1+2j,-j]$ starting at $n=29$, a two-sample delay
gives a peak of 7 at lag $+2$.

![A pulse shifted two samples later has a correlation magnitude peak of 7 at lag +2 samples.](diagrams/delay-correlation.drawio.svg)

<a name="dsp-corr-002"></a>

### Correlation in the frequency domain

The discrete-time Fourier transform over lag of the
[correlation sum](#dsp-corr-001) is $Y X^\ast$, where $Y$ and $X$
are the transforms of the observation and reference.

<a name="dsp-corr-003"></a>

### Correlation of random signals

For jointly wide-sense stationary signals, use the ensemble expectation.
Label finite-record estimates and specify their normalization and any
mean removal.

$$
R_{yx}[\ell]=\mathbb{E}\lbrace y[n+\ell]x^\ast[n]\rbrace.
$$

## Sources

- **Phase and delay.** Oppenheim and Verghese, [*Signals, Systems and Inference*](https://ocw.mit.edu/courses/6-011-introduction-to-communication-control-and-signal-processing-spring-2010/mit6_011s10_notes.pdf#page=39), MIT course notes, 2010, section 3.2. The notes express phase in radians. DSPlingo uses cycles.
- **Convolution and correlation.** Proakis and Manolakis, [*Digital Signal Processing*](https://www.pearson.com/en-gb/subject-catalog/p/digital-signal-processing-pearson-new-international-edition/P200000005255?view=educator), 4th ed., sections 2.3, 2.6, and 5.3.

## Convention Index

| ID | Convention |
|---|---|
| [DSP-PHASE-001](#dsp-phase-001) | Wrapped phase |
| [DSP-DELAY-001](#dsp-delay-001) | Positive delay |
| [DSP-DELAY-002](#dsp-delay-002) | Phase and group delay |
| [DSP-CONV-001](#dsp-conv-001) | Linear convolution |
| [DSP-CORR-001](#dsp-corr-001) | Correlation lag |
| [DSP-CORR-002](#dsp-corr-002) | Correlation in the frequency domain |
| [DSP-CORR-003](#dsp-corr-003) | Correlation of random signals |
