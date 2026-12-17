# DSPlingo — DSP Semantics and Conventions

**Unreleased pilot** · [Convention Index](#convention-index) · [Conversions](#conversions) · [References](#references)

Adopt the conventions you need. State local choices where they affect
interpretation and give the conversion at each interface.

## 1. Notation and units

<a name="dsp-unit-001"></a>

### Frequency, time and phase

Express frequency $f$ in Hz, time $t$ and delay $\tau$ in seconds,
and phase $\phi$ in cycles. One cycle is $2\pi$ radians.

<a name="dsp-unit-002"></a>

### Uniform sampling

At $f_s$ samples/s, the sample period is $T_s=1/f_s$ and $x[n]=x(nT_s)$.
A delay of $\tau$ seconds is $d=\tau f_s$ samples, possibly fractional.

<a name="dsp-unit-003"></a>

### Normalized frequency

Use $\nu=f/f_s$ in cycles/sample. A 1 kHz tone at 8,000 samples/s
advances by $0.125$ cycles per sample.

<a name="dsp-unit-004"></a>

### Phasor rotation

Use $e^{j2\pi\phi}$ with $j^2=-1$. Positive frequency rotates counterclockwise
in the I/Q plane, with I to the right and Q upward.

<a name="dsp-unit-005"></a>

### Signal roles

Use $x$ for the reference and $y$ for the observation. Write $x_p$ for a
real passband signal, $x_a$ for its analytic signal, and $x_b$ for its
complex baseband envelope.

## 2. Frequency and bandwidth

<a name="dsp-freq-001"></a>

### Aliasing and bin order

Frequencies separated by integer multiples of $f_s$ produce identical
sampled phasors. Use $[0,1)$ for native DFT order and $[-1/2,1/2)$ for
centered order in cycles/sample. For even lengths, the centered Nyquist
bin occurs once at $-f_s/2$.

<a name="dsp-freq-002"></a>

### Bandwidth and band edges

Measure bandwidth $B$ in Hz on the positive-frequency side for real signals
and across the full band for complex signals. A symmetric real passband
has positive edges $f_c\pm B/2$. Its envelope spans $[-B/2,B/2]$.

<a name="dsp-freq-003"></a>

### Bandwidth measures

Name the measure, such as spectral support, 3 dB, null-to-null, occupied
bandwidth (state the power percentage), or equivalent noise bandwidth
(state the reference gain and whether the integral is one-sided or two-sided).

## 3. Fourier transforms

<a name="dsp-xfrm-001"></a>

### Continuous-time Fourier transform

Use frequency in Hz. The forward and inverse integrals have unit scale.

$$
X(f)=\int_{-\infty}^{\infty} x(t)e^{-j2\pi ft}\thinspace dt,\qquad
x(t)=\int_{-\infty}^{\infty} X(f)e^{j2\pi ft}\thinspace df.
$$

<a name="dsp-xfrm-002"></a>

### Discrete-time Fourier transform

The DTFT is periodic in $\nu$ with period one. Invert over any one period.

$$
X(\nu)=\sum_{n=-\infty}^{\infty}x[n]e^{-j2\pi\nu n},\qquad
x[n]=\int_{-1/2}^{1/2}X(\nu)e^{j2\pi\nu n}\thinspace d\nu.
$$

<a name="dsp-xfrm-003"></a>

### Discrete Fourier transform

For an $N$-point DFT, bin $k$ represents $kf_s/N$ modulo $f_s$.
Apply the $1/N$ factor on inversion.

$$
X[k]=\sum_{n=0}^{N-1}x[n]e^{-j2\pi kn/N},\qquad
x[n]=\frac1N\sum_{k=0}^{N-1}X[k]e^{j2\pi kn/N}.
$$

<a name="dsp-xfrm-004"></a>

### Fourier series

Average $x$ times the negative-exponent phasor over one period to obtain
coefficient $c_k$. Synthesize by summing $c_k$ times the positive-exponent
phasor with no further scaling.

| Period | Analysis | Synthesis | Harmonics |
|---|---|---|---|
| $T$ seconds | $e^{-j2\pi kt/T}$ | $e^{j2\pi kt/T}$ | All integer $k$ |
| $N$ samples | $e^{-j2\pi kn/N}$ | $e^{j2\pi kn/N}$ | $k=0,\ldots,N-1$ |

## 4. Phase and delay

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

## 5. Convolution and correlation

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

## 6. Passband and complex baseband

<a name="dsp-bb-001"></a>

### Amplitude-preserving envelope

At carrier frequency $f_c \gt 0$, use $x_b=I+jQ$. A constant envelope of
magnitude $A$ gives a real sinusoid of peak amplitude $A$.

$$
x_p(t)=\mathrm{Re}\lbrace x_b(t)e^{j2\pi f_ct}\rbrace
=I(t)\cos(2\pi f_ct)-Q(t)\sin(2\pi f_ct).
$$

<a name="dsp-bb-002"></a>

### Analytic signal

Use $x_a=x_p+j\mathcal{H}\lbrace x_p\rbrace$ with Hilbert response
$-j\thinspace\mathrm{sgn}(f)$. This doubles positive-frequency amplitudes,
removes negative frequencies, and preserves DC. For sampled signals, use a
zero Hilbert response at Nyquist to preserve that component as well.

<a name="dsp-bb-003"></a>

### Downconversion gain

For separated bands, mix the real input down and low-pass filter with
unity gain over the envelope band and zero gain over the image.
For analytic input, use
$x_b(t)=x_a(t)e^{-j2\pi f_ct}$ directly.

$$
x_b(t)=2\thinspace\mathrm{LPF}\lbrace x_p(t)e^{-j2\pi f_ct}\rbrace.
$$

<a name="dsp-bb-004"></a>

### Passband and envelope power

For separated positive and negative bands, the long-term mean-square
powers satisfy $P_p=P_b/2$. For envelope support within $[-B/2,B/2]$,
$B/2 \lt f_c$ suffices. For direct sampling in the first Nyquist zone,
also require $f_c+B/2 \lt f_s/2$.

![Two mirrored real passbands each have width B. The complex envelope occupies one band of width B centered on zero.](diagrams/passband-baseband.drawio.svg)

<a name="dsp-bb-005"></a>

### Delay at a fixed carrier reference

If $y_p(t)=x_p(t-\tau)$, using the same carrier phase reference at both
ends gives a delayed envelope and a constant rotation.

$$
y_b(t)=x_b(t-\tau)e^{-j2\pi f_c\tau}.
$$

<a name="dsp-bb-006"></a>

### Equivalent baseband filter

For a real linear time-invariant system with response $H_p$, assume
separated signal bands and a common carrier reference at input and output.
At offset $f$ in the envelope band,

$$
H_{\mathrm{eq}}(f)=H_p(f_c+f),\qquad Y_b(f)=H_{\mathrm{eq}}(f)X_b(f).
$$

If $H_b$ is the transform of the [amplitude-preserving envelope](#dsp-bb-001)
of the system’s bandpass impulse response, then $H_{\mathrm{eq}}=H_b/2$ in that band.

## 7. Energy, power and level

<a name="dsp-pwr-001"></a>

### Signal energy

Use $E=\int_{-\infty}^{\infty}\lvert x(t)\rvert^2\thinspace dt$ for a waveform and
$E_d=\sum_n\lvert x[n]\rvert^2$ for a sequence. For uniform samples,
use $T_s E_d$ to approximate the waveform energy.

For the $N$ samples transformed by the [DFT](#dsp-xfrm-003), Parseval’s relation gives

$$
\sum_{n=0}^{N-1}\lvert x[n]\rvert^2
=\frac{1}{N}\sum_{k=0}^{N-1}\lvert X[k]\rvert^2.
$$

<a name="dsp-pwr-002"></a>

### Mean-square power

Average $\lvert x\rvert^2$ over the stated interval or ensemble. For
$x=I+jQ$, average $I^2+Q^2$. To convert mean-square voltage to watts
across a resistance $R$, divide by $R$ and state the load.

<a name="dsp-pwr-003"></a>

### Power spectral density

Use two-sided power spectral density (PSD) per Hz unless labeled otherwise.
Integrate over the stated band to obtain power. For sampled data, over
one Nyquist interval, $S_f(f)=S_\nu(f/f_s)/f_s$.

<a name="dsp-pwr-004"></a>

### Decibel reference

Report $10\log_{10}(P/P_{\mathrm{ref}})$ dB and name the reference.
For **dB re 1**, the reference is unit mean square in the chosen units.

<a name="dsp-pwr-005"></a>

### Full-scale level

For both real and complex signals, use $P_{\mathrm{ref}}=A_{\mathrm{FS}}^2$
for dBFS, where $A_{\mathrm{FS}}$ is the declared full-scale amplitude of one axis.

A complex tone of magnitude $A_{\mathrm{FS}}$ reads 0 dBFS. A real sinusoid
below Nyquist with the same peak amplitude reads $-3.01$ dBFS over whole periods.

A constant complex signal with both I and Q at full scale reads $+3.01$ dBFS.
Rotating it onto either axis gives that component a magnitude of
$\sqrt{2}\thinspace A_{\mathrm{FS}}$, which [can clip](#dsp-fixed-007).

## 8. Noise

<a name="dsp-noise-001"></a>

### Bandpass noise and quadrature densities

For zero-mean white noise in symmetric rectangular passbands, use the
following two-sided densities. The real signal occupies two mirrored
bands of width $B$ each.

| Representation | PSD per Hz in band | Total width | Noise power |
|---|---|---|---|
| Real passband | $N_0/2$ | $2B$ | $N_0B$ |
| Amplitude-preserving envelope | $2N_0$ | $B$ | $2N_0B$ |
| Each quadrature | $N_0$ | $B$ | $N_0B$ |

<a name="dsp-noise-002"></a>

### Complex noise variance

For zero-mean proper complex noise $w$, use
$\sigma^2=\mathbb{E}\lbrace\lvert w\rvert^2\rbrace$ and $\sigma^2/2$
per quadrature. A flat total two-sided density $S$ over one Nyquist
interval gives $\sigma^2=S f_s$.

<a name="dsp-noise-003"></a>

### Symbol and bit energy

In $E_s/N_0$ and $E_b/N_0$, use average real passband energy per symbol
and per bit, respectively. For $k$ bits per symbol, $E_b=E_s/k$.
State which bits count. With separated bands, the amplitude-preserving
envelope carries $2E_s$ per symbol on average.

<a name="dsp-noise-004"></a>

### Signal-to-noise ratio

Use signal power divided by total noise power in the stated bandwidth.
With $M$ samples per symbol and complex noise density $2N_0$ across
the full Nyquist interval, the linear baseband sample SNR is $(E_s/N_0)/M$.
Distinguish theoretical values from estimates.

## 9. Fixed point

<a name="dsp-fixed-001"></a>

### Integer encoding and scale

For uniform zero-offset scaling, $x=q s$ with stored integer $q$ and
step $s \gt 0$. State the encoding, word length $W$, and step.
Binary scaling with $F$ fractional bits uses $s=2^{-F}$.

<a name="dsp-fixed-002"></a>

### Full scale and code limits

Declare full scale separately from the representable limits. For signed
two’s complement, the examples use $A_{\mathrm{FS}}=2^{W-1}s$.
With that choice, values range from $-A_{\mathrm{FS}}$ through $A_{\mathrm{FS}}-s$.

<a name="dsp-fixed-003"></a>

### Exact unity

**Preferred practice.** When practical, choose a scale that represents
$+1$ exactly. With 16 signed bits and 14 fractional bits, unity is code
16,384. It gives 0 dB re 1 and $-6.02$ dBFS for $A_{\mathrm{FS}}=2$.

<a name="dsp-fixed-004"></a>

### Rounding and overflow

State the rounding rule, tie handling, and overflow policy at each
quantization boundary. Floor rounds toward negative infinity.
Truncation toward zero differs for negative nonintegers.

<a name="dsp-fixed-005"></a>

### Quantization error

Define error as output minus input. Under a uniform error model without
overload, nearest rounding gives zero mean and variance $s^2/12$ per
component. Floor gives mean $-s/2$. Uniformity alone does not imply whiteness.

<a name="dsp-fixed-006"></a>

### Phase words

A common $W$-bit phase word spans one cycle with step $2^{-W}$.
Unsigned codes give $[0,1)$ and two’s-complement codes give $[-1/2,1/2)$.
At this scale, modular overflow implements phase wrapping.

<a name="dsp-fixed-007"></a>

### Rotation without clipping

For arbitrary rotation, the peak magnitude must fit both signs of both
axes. Allow for arithmetic error. Average dBFS alone cannot establish
this margin.

![A complex sample can fit both component limits yet clip after rotation. Only the inscribed disk fits at every angle.](diagrams/iq-rotation.drawio.svg)

## Conversions

| Quantity | Other convention | DSPlingo |
|---|---|---|
| Phase | $\theta$ in radians | $\phi=\theta/(2\pi)$ cycles |
| Frequency | $\Omega$ in rad/s | $f=\Omega/(2\pi)$ Hz |
| Normalized frequency | $\omega$ in rad/sample | $\nu=\omega/(2\pi)$ cycles/sample |
| Bandwidth | Symmetric band with half-width $b$ | $B=2b$ |
| Cross-correlation | $\phi_{xy}[m]=\mathbb{E}\lbrace x[n]y[n+m]\rbrace$ for jointly wide-sense stationary real signals | $R_{yx}[\ell]=\phi_{xy}[\ell]$. Swap the subscripts and keep the lag sign. |
| Complex envelope | Power-preserving envelope $u$ | $x_b=\sqrt{2}\thinspace u$ for the same carrier convention |
| PSD of a real signal | One-sided density | Halve the interior density and mirror it. Keep DC and any Nyquist bin once. |
| Phase noise | One-sided $S_{\theta,1}=2\mathcal{L}$ in rad²/Hz. Use linear $\mathcal{L}$. | Two-sided $S_{\phi,2}(f)=S_{\theta,1}(\lvert f\rvert)/(8\pi^2)$ in cycles²/Hz at nonzero modulation frequency $f$. |
| Full-scale level | Full-scale sine defined as 0 dBFS | Subtract $10\log_{10}2$ dB for the same peak reference. |

## References

Where a reference uses angular units, convert with the table above.

- **Units, sampling and Fourier analysis.** Oppenheim, Willsky and Nawab, [*Signals and Systems*](https://www.pearson.com/en-us/subject-catalog/p/signals-and-systems/P200000003155), 2nd ed., chapters 3–5 and 7.
- **Discrete spectra.** Oppenheim and Schafer, *Discrete-Time Signal Processing*, 3rd ed., Pearson, 2010. Problem 8.60 gives Parseval’s relation for the DFT. Appendix A.3 uses the same cross-correlation order as DSPlingo. Equation (2.178) in the 1989 edition reverses the subscripts. Convert with the table above.
- **Equivalent noise bandwidth.** Harris, [“On the use of windows for harmonic analysis with the discrete Fourier transform”](https://doi.org/10.1109/PROC.1978.10837), *Proc. IEEE*, 66(1), 1978.
- **Phase and delay.** Oppenheim and Verghese, *Signals, Systems and Inference*, Pearson, 2016, chapter 2.
- **Convolution and correlation.** Proakis and Manolakis, [*Digital Signal Processing*](https://www.pearson.com/en-gb/subject-catalog/p/digital-signal-processing-pearson-new-international-edition/P200000005255?view=educator), 4th ed., sections 2.3, 2.6, and 5.3.
- **Analytic signals.** Marple, [“Computing the discrete-time ‘analytic’ signal via FFT”](https://doi.org/10.1109/78.782222), *IEEE Trans. Signal Processing*, 47(9), 1999.
- **Down-conversion.** Lyons, [*Understanding Digital Signal Processing*](https://www.informit.com/store/understanding-digital-signal-processing-9780131089891), 2nd ed., Prentice Hall, 2004, section 8.7. Lyons mixes a real input with no gain. DSPlingo doubles the filtered result.
- **Energy, power, random signals, baseband filtering and noise.** Proakis and Salehi, [*Digital Communications*](https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html), 5th ed., chapter 2. Section 2.1–4 uses the impulse response envelope and includes $1/2$ in the output equation.
- **Phase noise.** Rubiola and Vernotte, [“The Companion of Enrico’s Chart for Phase Noise and Two-Sample Variances”](https://doi.org/10.1109/TMTT.2023.3238267), *IEEE Trans. Microwave Theory and Techniques*, 71(7), 2023, equation (4). Their $\varphi$ denotes phase in radians ($\theta$ here).
- **Quantization.** Widrow, Kollár and Liu, [“Statistical theory of quantization”](https://doi.org/10.1109/19.492748), *IEEE Trans. Instrumentation and Measurement*, 45(2), 1996.

The dBFS reference is a DSPlingo convention.

## Convention Index

| ID | Convention |
|---|---|
| [DSP-UNIT-001](#dsp-unit-001) | Frequency, time and phase |
| [DSP-UNIT-002](#dsp-unit-002) | Uniform sampling |
| [DSP-UNIT-003](#dsp-unit-003) | Normalized frequency |
| [DSP-UNIT-004](#dsp-unit-004) | Phasor rotation |
| [DSP-UNIT-005](#dsp-unit-005) | Signal roles |
| [DSP-FREQ-001](#dsp-freq-001) | Aliasing and bin order |
| [DSP-FREQ-002](#dsp-freq-002) | Bandwidth and band edges |
| [DSP-FREQ-003](#dsp-freq-003) | Bandwidth measures |
| [DSP-XFRM-001](#dsp-xfrm-001) | Continuous-time Fourier transform |
| [DSP-XFRM-002](#dsp-xfrm-002) | Discrete-time Fourier transform |
| [DSP-XFRM-003](#dsp-xfrm-003) | Discrete Fourier transform |
| [DSP-XFRM-004](#dsp-xfrm-004) | Fourier series |
| [DSP-PHASE-001](#dsp-phase-001) | Wrapped phase |
| [DSP-DELAY-001](#dsp-delay-001) | Positive delay |
| [DSP-DELAY-002](#dsp-delay-002) | Phase and group delay |
| [DSP-CONV-001](#dsp-conv-001) | Linear convolution |
| [DSP-CORR-001](#dsp-corr-001) | Correlation lag |
| [DSP-CORR-002](#dsp-corr-002) | Correlation in the frequency domain |
| [DSP-CORR-003](#dsp-corr-003) | Correlation of random signals |
| [DSP-BB-001](#dsp-bb-001) | Amplitude-preserving envelope |
| [DSP-BB-002](#dsp-bb-002) | Analytic signal |
| [DSP-BB-003](#dsp-bb-003) | Downconversion gain |
| [DSP-BB-004](#dsp-bb-004) | Passband and envelope power |
| [DSP-BB-005](#dsp-bb-005) | Delay at a fixed carrier reference |
| [DSP-BB-006](#dsp-bb-006) | Equivalent baseband filter |
| [DSP-PWR-001](#dsp-pwr-001) | Signal energy |
| [DSP-PWR-002](#dsp-pwr-002) | Mean-square power |
| [DSP-PWR-003](#dsp-pwr-003) | Power spectral density |
| [DSP-PWR-004](#dsp-pwr-004) | Decibel reference |
| [DSP-PWR-005](#dsp-pwr-005) | Full-scale level |
| [DSP-NOISE-001](#dsp-noise-001) | Bandpass noise and quadrature densities |
| [DSP-NOISE-002](#dsp-noise-002) | Complex noise variance |
| [DSP-NOISE-003](#dsp-noise-003) | Symbol and bit energy |
| [DSP-NOISE-004](#dsp-noise-004) | Signal-to-noise ratio |
| [DSP-FIXED-001](#dsp-fixed-001) | Integer encoding and scale |
| [DSP-FIXED-002](#dsp-fixed-002) | Full scale and code limits |
| [DSP-FIXED-003](#dsp-fixed-003) | Exact unity |
| [DSP-FIXED-004](#dsp-fixed-004) | Rounding and overflow |
| [DSP-FIXED-005](#dsp-fixed-005) | Quantization error |
| [DSP-FIXED-006](#dsp-fixed-006) | Phase words |
| [DSP-FIXED-007](#dsp-fixed-007) | Rotation without clipping |
