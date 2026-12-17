# DSPlingo — DSP Semantics and Conventions

**v0.2.0** · [Convention Index](#convention-index) · [Defined Terms](#defined-terms) · [Conversions](#conversions) · [References](#references)

Adopt the conventions you need. State local choices where they affect
interpretation and give the conversion at each interface.

In the conventions, bold marks a term’s definition. That meaning applies
throughout DSPlingo. [Defined Terms](#defined-terms) links to each definition.

## 1. Notation and units

<a name="dsp-unit-001"></a>

### Frequency, time, and phase

Express **frequency** $f$ in Hz, time $t$ and [delay](#dsp-delay-001) $\tau$ in seconds,
and **phase** $\phi$ in cycles. One cycle is $2\pi$ radians.

Where the total [unwrapped phase](#dsp-phase-001) $\phi(t)$ is differentiable,
**instantaneous frequency** $f_{\mathrm{inst}}(t)$ is $d\phi(t)/dt$ in Hz.
Differentiating unwrapped phase relative to a [reference carrier](#dsp-bb-001)
at $f_c$ gives $f_{\mathrm{inst}}(t)-f_c$.

<a name="dsp-unit-002"></a>

### Uniform sampling

At a **sample rate** $f_s$ in samples/s, the **sample period** $T_s$ is
$1/f_s$ seconds and $x[n]=x(nT_s)$. For a delay of $\tau$ seconds, the
**delay in samples** $d$ is $\tau f_s$, possibly fractional.

<a name="dsp-unit-003"></a>

### Normalized frequency

Use **normalized frequency** $\nu$ in cycles/sample, where $\nu=f/f_s$.
A 1 kHz tone at 8,000 samples/s advances by $0.125$ cycles per sample.

<a name="dsp-unit-004"></a>

### Phasor rotation

Use the **unit phasor** $e^{j2\pi\phi}$ with $j^2=-1$. Each **I/Q component**
of a complex signal is either its real part I or its imaginary part Q.
With I to the right and Q upward, positive frequency rotates the phasor
counterclockwise.

<a name="dsp-unit-005"></a>

### Signal roles

When comparing two signals, call them the **reference signal** $x$ and the
**observed signal** $y$. For a **real passband signal** $x_p$, write $x_a$ for
its [analytic signal](#dsp-bb-002) and $x_b$ for its
[amplitude-preserving envelope](#dsp-bb-001).

## 2. Frequency and bandwidth

<a name="dsp-freq-001"></a>

### Aliasing and bin order

With the same initial phase, unit phasors at frequencies separated by integer
multiples of $f_s$ have identical samples. The **Nyquist frequency** is $f_s/2$.
A **Nyquist interval** is any half-open frequency interval of width $f_s$,
such as $[-f_s/2,f_s/2)$.

Use $[0,1)$ for native DFT order and $[-1/2,1/2)$ for
centered order in cycles/sample. For even lengths, the centered Nyquist
bin occurs once at $-f_s/2$.

<a name="dsp-freq-002"></a>

### Bandwidth and band edges

Measure **bandwidth** $B$ in Hz on the positive-frequency side for real signals
and across the full band for complex signals. A symmetric real passband
centered at [carrier frequency](#dsp-bb-001) $f_c$ has positive edges
$f_c\pm B/2$. Its [amplitude-preserving envelope](#dsp-bb-001) $x_b$
spans $[-B/2,B/2]$.

A signal’s **spectral support** is the smallest closed set of frequencies
outside which its spectrum vanishes.

A real passband signal has **separated bands** when the spectrum of $x_b$,
shifted up by $f_c$, lies entirely above DC. Its mirror then lies entirely
below DC. For $x_b$ with spectral support within $[-B/2,B/2]$,
$B/2 \lt f_c$ suffices. A 3 dB bandwidth alone does not guarantee this.

<a name="dsp-freq-003"></a>

### Bandwidth measures

Name the measure, such as spectral support, 3 dB, null-to-null, occupied
bandwidth (state the power percentage), or equivalent noise bandwidth
(state the gain used for normalization and the frequency range of integration).

## 3. Fourier transforms

<a name="dsp-xfrm-001"></a>

### Continuous-time Fourier transform

Use frequency in Hz. The forward and inverse integrals have unit scale.

$$
X(f)=\int_{-\infty}^{\infty} x(t)e^{-j2\pi ft}\thinspace dt,\qquad
x(t)=\int_{-\infty}^{\infty} X(f)e^{j2\pi ft}\thinspace df.
$$

For a linear time-invariant system initially at rest, the **impulse response** $h$
is the output for a unit impulse at time zero. The **frequency response** $H$
is the Fourier transform of $h$ where that transform exists.

<a name="dsp-xfrm-002"></a>

### Discrete-time Fourier transform

The DTFT is periodic in $\nu$ with period one. Invert over any one period.
When comparing $X(f)$ with $X(\nu)$, label the continuous-time transform
and the DTFT explicitly.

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

Average $x$ times the negative-exponent unit phasor over one period to obtain
coefficient $c_k$. Synthesize by summing $c_k$ times the positive-exponent
unit phasor with no further scaling.

| Period | Analysis | Synthesis | Harmonics |
|---|---|---|---|
| $T$ seconds | $e^{-j2\pi kt/T}$ | $e^{j2\pi kt/T}$ | All integer $k$ |
| $N$ samples | $e^{-j2\pi kn/N}$ | $e^{j2\pi kn/N}$ | $k=0,\ldots,N-1$ |

## 4. Phase and delay

<a name="dsp-phase-001"></a>

### Wrapped and unwrapped phase

To express phase $\phi$ in the half-open interval $[a,a+1)$, use

$$
\mathrm{wrap}_a(\phi)=\phi-\lfloor\phi-a\rfloor.
$$

State the interval. Prefer $[-1/2,1/2)$ for differences and use $[0,1)$
when convenient for cycle position. A shift of $-0.25$ cycles is the same
rotation as $0.75$ cycles.

For $z=I+jQ\ne 0$, take the four-quadrant angle in radians, convert to
cycles, and wrap to the stated interval. Phase is undefined at zero.

$$
\mathrm{phase}_a(z)=\mathrm{wrap}_a\left(\frac{\mathrm{atan2}(Q,I)}{2\pi}\right).
$$

On an interval where phase is defined, **unwrapped phase** varies
continuously and agrees with wrapped phase modulo one cycle.

<a name="dsp-delay-001"></a>

### Positive delay

A positive **delay** $\tau$ places the observed signal later than the
reference signal. For the unit phasor $e^{j2\pi ft}$, the unwrapped phase
shift is negative at positive frequency.

$$
y(t)=x(t-\tau),\qquad \Delta\phi(f)=-f\tau.
$$

<a name="dsp-delay-002"></a>

### Phase and group delay

Use the [unwrapped phase](#dsp-phase-001) $\phi_H(f)$ of the
[frequency response](#dsp-xfrm-001) in cycles. Both delays are in seconds.

| Quantity | Value | Condition |
|---|---|---|
| **Phase delay** | $-\phi_H(f)/f$ | Phase defined and $f\ne 0$ |
| **Group delay** | $-d\phi_H(f)/df$ | Phase differentiable at $f$ |

When reporting phase delay, state a frequency and its unwrapped phase
for each band over which phase is continuous. Adding one cycle to
the phase changes phase delay by $-1/f$ seconds and leaves group delay unchanged.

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

Put the [observed signal](#dsp-unit-005) first and conjugate the reference
signal. In the unnormalized **correlation sum** $r_{yx}[\ell]$, the integer
**lag** $\ell$ in samples pairs $y[n+\ell]$ with $x[n]$. A positive lag
selects a later observed sample.

For an isolated pulse $x$ and a copy $y$ delayed by an integer $d$ samples,
the magnitude of the full correlation sum peaks at $\ell=d$.

$$
r_{yx}[\ell]=\sum_n y[n+\ell]x^\ast[n].
$$

For the pulse $[1,1+2j,-j]$ starting at $n=29$, a two-sample delay
gives a peak of 7 at lag $+2$.

![A pulse shifted two samples later has a correlation magnitude peak of 7 at lag +2 samples.](diagrams/delay-correlation.drawio.svg)

<a name="dsp-corr-002"></a>

### Correlation in the frequency domain

The discrete-time Fourier transform over lag of the
[correlation sum](#dsp-corr-001) is $Y X^\ast$, where $Y$ and $X$
are the transforms of the observed and reference signals.

<a name="dsp-corr-003"></a>

### Correlation of random signals

For jointly wide-sense stationary signals, the **ensemble correlation**
$R_{yx}[\ell]$ is the expectation below. Label finite-record estimates and
specify their normalization and any mean removal.

$$
R_{yx}[\ell]=\mathrm{E}\lbrace y[n+\ell]x^\ast[n]\rbrace.
$$

## 6. Passband and complex baseband

<a name="dsp-bb-001"></a>

### Amplitude-preserving envelope

A **reference carrier** is a unit phasor rotating at a positive
**carrier frequency** $f_c$. The default $e^{j2\pi f_ct}$ has zero phase
at $t=0$. Equations in this section use that default unless stated otherwise.

Use the **amplitude-preserving envelope** $x_b$ with $x_b=I+jQ$. A constant
$x_b$ of magnitude $A$ gives a real sinusoid of peak amplitude $A$.

$$
x_p(t)=\mathrm{Re}\lbrace x_b(t)e^{j2\pi f_ct}\rbrace
=I(t)\cos(2\pi f_ct)-Q(t)\sin(2\pi f_ct).
$$

<a name="dsp-bb-002"></a>

### Analytic signal

Form the **analytic signal** $x_a$ as
$x_a=x_p+j\thinspace\mathrm{Hilbert}\lbrace x_p\rbrace$, where the Hilbert transform has
frequency response $-j\thinspace\mathrm{sgn}(f)$. This doubles
positive-frequency amplitudes, removes negative frequencies, and preserves DC.
For sampled signals, set the Hilbert frequency response to zero at the Nyquist
frequency to preserve content there as well.

<a name="dsp-bb-003"></a>

### Downconversion gain

For [separated bands](#dsp-freq-002), multiply the real passband signal by
the conjugate of the default [reference carrier](#dsp-bb-001),
low-pass filter with unity gain over the band of $x_b$
and zero gain over the image, and double the result.
For the analytic signal, use
$x_b(t)=x_a(t)e^{-j2\pi f_ct}$ directly.

$$
x_b(t)=2\thinspace\mathrm{LPF}\lbrace x_p(t)e^{-j2\pi f_ct}\rbrace.
$$

To express $x_b$ in another reference carrier, apply the
[change of reference carrier](#dsp-bb-007) to the result.

<a name="dsp-bb-004"></a>

### Passband and envelope power

For [separated bands](#dsp-freq-002), the long-term power $P_p$ of $x_p$ and
$P_b$ of $x_b$ satisfy $P_p=P_b/2$. For direct sampling of a symmetric band
below the Nyquist frequency, also require $f_c+B/2 \lt f_s/2$ with $B$
measured by spectral support.

![Two mirrored real passbands each have width B. The amplitude-preserving envelope occupies one band of width B centered on zero.](diagrams/passband-baseband.drawio.svg)

<a name="dsp-bb-005"></a>

### Delay at a fixed reference carrier

If $y_p(t)=x_p(t-\tau)$, using the same [reference carrier](#dsp-bb-001) at both
ends delays $x_b$ and adds a constant rotation.

$$
y_b(t)=x_b(t-\tau)e^{-j2\pi f_c\tau}.
$$

<a name="dsp-bb-006"></a>

### Equivalent baseband filter

For a real linear time-invariant system with frequency response $H_p$,
assume [separated bands](#dsp-freq-002) and a common
[reference carrier](#dsp-bb-001) at input and output. For baseband frequency
$f$ within the band of $X_b$,

$$
H_{\mathrm{eq}}(f)=H_p(f_c+f),\qquad Y_b(f)=H_{\mathrm{eq}}(f)X_b(f).
$$

Form the [amplitude-preserving envelope](#dsp-bb-001) of the bandpass
[impulse response](#dsp-xfrm-001) with zero carrier phase at the impulse,
even if the signals share another initial phase. Its transform $H_b$
gives $H_{\mathrm{eq}}=H_b/2$ in that band.

<a name="dsp-bb-007"></a>

### Change of reference carrier

Express two [reference carriers](#dsp-bb-001) at constant frequencies
on a common time axis $t$ with the same origin and rate. Measure both
offsets as reference carrier 2 minus reference carrier 1. The
**carrier frequency offset** $\Delta f$ is the frequency difference in Hz.
The **carrier phase offset** $\phi_0$ is the phase difference in cycles at $t=0$.

If reference carrier 1 is the default $e^{j2\pi f_ct}$, reference carrier 2 is
$e^{j2\pi((f_c+\Delta f)t+\phi_0)}$.

To express the same signal relative to reference carrier 2, rotate its
amplitude-preserving envelope by $-(\Delta f t+\phi_0)$ cycles.

$$
x_{b,2}(t)=x_{b,1}(t)e^{-j2\pi(\Delta f t+\phi_0)}.
$$

A receiver’s reference carrier 1 Hz higher makes a constant nonzero
envelope rotate clockwise once per second.

For a [delayed copy](#dsp-bb-005), use the original carrier frequency $f_c$
for the delay rotation and observation time $t$ for the change of reference carrier.

$$
y_{b,2}(t)=x_{b,1}(t-\tau)e^{-j2\pi f_c\tau}e^{-j2\pi(\Delta f t+\phi_0)}.
$$

## 7. Energy, power, and level

<a name="dsp-pwr-001"></a>

### Signal energy

For **signal energy**, use $E=\int_{-\infty}^{\infty}\lvert x(t)\rvert^2\thinspace dt$
for a continuous-time signal and $E_d=\sum_n\lvert x[n]\rvert^2$ for a sampled
signal. For uniform samples, use $T_s E_d$ to approximate $E$.

For the $N$ samples transformed by the [DFT](#dsp-xfrm-003), Parseval’s relation gives

$$
\sum_{n=0}^{N-1}\lvert x[n]\rvert^2
=\frac{1}{N}\sum_{k=0}^{N-1}\lvert X[k]\rvert^2.
$$

<a name="dsp-pwr-002"></a>

### Mean-square power

Signal **power** $P$ is the average of $\lvert x\rvert^2$ over the stated
interval or ensemble. For $x=I+jQ$, average $I^2+Q^2$. To convert mean-square
voltage to watts across a load resistance $R_L$, divide by $R_L$ and state the load.

<a name="dsp-pwr-003"></a>

### Power spectral density

Integrate **power spectral density** (PSD) over the stated band to obtain power.
Use **two-sided PSD** per Hz, covering negative and positive frequencies,
unless labeled otherwise. For a real signal, **one-sided PSD** combines the
mirrored contributions at nonnegative frequencies, counting DC and any Nyquist
bin once.

For sampled signals, the PSD $S_f$ per Hz and $S_\nu$ per cycle/sample satisfy
$S_f(f)=S_\nu(f/f_s)/f_s$ over one [Nyquist interval](#dsp-freq-001).

<a name="dsp-pwr-004"></a>

### Decibel reference

Report a **decibel level** as $10\log_{10}(P/P_{\mathrm{ref}})$ dB and state the
**reference power** $P_{\mathrm{ref}}$ in the units of $P$. Take any average
before the logarithm. For **dB re 1**, the reference power is unit mean square
in the chosen units.

<a name="dsp-pwr-005"></a>

### Full-scale level

For both real and complex signals, **dBFS** uses the reference power
$P_{\mathrm{ref}}=A_{\mathrm{FS}}^2$. Declare the **full-scale amplitude**
$A_{\mathrm{FS}}$ for a real signal or for either I/Q component of a complex
signal, with the same value for I and Q.

A complex tone of magnitude $A_{\mathrm{FS}}$ reads 0 dBFS. A real sinusoid
below the Nyquist frequency with the same peak amplitude reads $-3.01$ dBFS
over whole periods.

A constant complex signal with $I=Q=A_{\mathrm{FS}}$ reads $+3.01$ dBFS.
Rotating it onto either axis gives that I/Q component a magnitude of
$\sqrt{2}\thinspace A_{\mathrm{FS}}$, which [can clip](#dsp-fixed-007).

## 8. Noise

<a name="dsp-noise-001"></a>

### Passband noise and I/Q component PSDs

For zero-mean white noise in symmetric rectangular passbands, the
**passband noise density** $N_0$ is the in-band [one-sided PSD](#dsp-pwr-003)
of the real passband noise, which occupies two mirrored bands of width $B$ each.
The table gives two-sided PSDs.

| Representation | PSD per Hz in band | Total width | Noise power |
|---|---|---|---|
| Real passband | $N_0/2$ | $2B$ | $N_0B$ |
| [Amplitude-preserving envelope](#dsp-bb-001) | $2N_0$ | $B$ | $2N_0B$ |
| Each I/Q component | $N_0$ | $B$ | $N_0B$ |

<a name="dsp-noise-002"></a>

### Complex noise variance

For zero-mean proper complex noise $w$, use the
expectation $\sigma^2=\mathrm{E}\lbrace\lvert w\rvert^2\rbrace$ and $\sigma^2/2$
per I/Q component. A flat two-sided PSD $S$ of $w$ over one
[Nyquist interval](#dsp-freq-001) gives $\sigma^2=S f_s$.

<a name="dsp-noise-003"></a>

### Symbol and bit energy

The **symbol energy** $E_s$ and **bit energy** $E_b$ are the average energies
of the real passband signal per symbol and per bit. In $E_s/N_0$ and $E_b/N_0$,
use the [passband noise density](#dsp-noise-001) $N_0$. For $K$ bits per
symbol, $E_b=E_s/K$. State which bits count. With
[separated bands](#dsp-freq-002), the
[amplitude-preserving envelope](#dsp-bb-001) carries $2E_s$ per symbol on average.

<a name="dsp-noise-004"></a>

### Signal-to-noise ratio

Use signal power divided by total noise power in the stated bandwidth.
Sample the amplitude-preserving envelope at $M$ samples per symbol, with
two-sided [noise PSD](#dsp-noise-001) $2N_0$ across one Nyquist interval.
With [separated bands](#dsp-freq-002), its [energy per symbol](#dsp-noise-003)
is $2E_s$. The factors of two cancel, so the linear sample SNR is
$(E_s/N_0)/M$. Distinguish theoretical values from estimates.

## 9. Fixed point

<a name="dsp-fixed-001"></a>

### Integer encoding and scale

For uniform zero-offset scaling, $x=q s$ with **stored integer** $q$ and
positive **quantization step** $s$. State the encoding, word length $W$, and $s$.
Binary scaling with $F$ fractional bits uses $s=2^{-F}$.

<a name="dsp-fixed-002"></a>

### Full-scale amplitude and representable limits

Declare the [full-scale amplitude](#dsp-pwr-005) separately from the
representable limits. For signed two’s complement, the examples use
$A_{\mathrm{FS}}=2^{W-1}s$. With that choice, values range from $-A_{\mathrm{FS}}$ through $A_{\mathrm{FS}}-s$.

<a name="dsp-fixed-003"></a>

### Exact unity

*Preferred practice.* When practical, choose a quantization step that represents
$+1$ exactly. With 16 signed bits and 14 fractional bits, unity has stored
integer 16,384. It gives 0 dB re 1 and $-6.02$ dBFS for $A_{\mathrm{FS}}=2$.

<a name="dsp-fixed-004"></a>

### Rounding and overflow

State the rounding rule, tie handling, and overflow policy at each
quantization boundary. Floor rounds toward negative infinity.
Truncation toward zero differs for negative nonintegers.

<a name="dsp-fixed-005"></a>

### Quantization error

Define **quantization error** as output minus input. Under a uniform error
model without overload, nearest rounding gives zero mean and variance $s^2/12$
for each scalar quantizer. Floor gives mean $-s/2$. Apply the model to I and Q
individually when each is quantized. Uniformity alone does not imply whiteness.

<a name="dsp-fixed-006"></a>

### Phase words

A common $W$-bit **phase word** spans one cycle with quantization step $2^{-W}$
cycles. The same bits give a phase in $[0,1)$ when read as unsigned and in
$[-1/2,1/2)$ when read as two’s complement. Modular overflow then implements
[phase wrapping](#dsp-phase-001).

<a name="dsp-fixed-007"></a>

### Rotation without clipping

For arbitrary rotation, the peak magnitude must fit the
[representable limits](#dsp-fixed-002) in both directions on both axes. Allow
for arithmetic error. A decibel level in dBFS reports average power, which
alone cannot establish this margin.

![A complex sample can fit both I/Q component limits yet clip after rotation. Only the inscribed disk fits at every angle.](diagrams/iq-rotation.drawio.svg)

## Conversions

| Quantity | Other convention | DSPlingo |
|---|---|---|
| Phase | $\theta$ in radians | $\phi=\theta/(2\pi)$ cycles |
| Frequency | $\Omega$ in rad/s | $f=\Omega/(2\pi)$ Hz |
| Normalized frequency | $\omega$ in rad/sample | $\nu=\omega/(2\pi)$ cycles/sample |
| Bandwidth | Symmetric band with half-width $b$ | $B=2b$ |
| Ensemble correlation | $\phi_{xy}[m]=\mathrm{E}\lbrace x[n]y[n+m]\rbrace$ for jointly wide-sense stationary real signals | $R_{yx}[\ell]=\phi_{xy}[\ell]$. Swap the subscripts and keep the lag sign. |
| Complex envelope | Power-preserving envelope $u$ | $x_b=\sqrt{2}\thinspace u$ for the same reference carrier |
| PSD of a real signal | One-sided PSD | Halve the interior PSD and mirror it. Keep DC and any Nyquist bin once. |
| Phase noise | One-sided PSD $S_{\theta,1}=2ℒ$ in rad²/Hz. Use linear $ℒ$. | Two-sided PSD $S_{\phi,2}(f)=S_{\theta,1}(\lvert f\rvert)/(8\pi^2)$ in cycles²/Hz at nonzero modulation frequency $f$. |
| Full-scale level | Full-scale sine defined as 0 dBFS | Subtract $10\log_{10}2$ dB for the same full-scale amplitude. |

## References

Where a source uses angular units, convert with the table above.

- **Units, sampling, and Fourier analysis.** Oppenheim, Willsky, and Nawab, [*Signals and Systems*](https://www.pearson.com/en-us/subject-catalog/p/signals-and-systems/P200000003155), 2nd ed., chapters 3–5 and 7.
- **Discrete spectra.** Oppenheim and Schafer, *Discrete-Time Signal Processing*, 3rd ed., Pearson, 2010. Problem 8.60 gives Parseval’s relation for the DFT. Appendix A.3 uses the same cross-correlation order as DSPlingo. Equation (2.178) in the 1989 edition reverses the subscripts. Convert with the table above. Equation (4.14b) in the 3rd edition uses “Nyquist frequency” for the highest frequency in the signal. DSPlingo uses it for $f_s/2$.
- **Equivalent noise bandwidth.** Harris, [“On the use of windows for harmonic analysis with the discrete Fourier transform”](https://doi.org/10.1109/PROC.1978.10837), *Proc. IEEE*, 66(1), 1978.
- **Phase and delay.** Oppenheim and Verghese, *Signals, Systems and Inference*, Pearson, 2016, chapter 2.
- **Phase and instantaneous frequency.** In Oppenheim and Schafer, 3rd ed., equations (5.5)–(5.6) give principal phase in $(-\pi,\pi]$ and the ambiguity in multiples of $2\pi$. The chirp example (10.20) gives instantaneous frequency in rad/s.
- **Convolution and correlation.** Proakis and Manolakis, [*Digital Signal Processing*](https://www.pearson.com/en-gb/subject-catalog/p/digital-signal-processing-pearson-new-international-edition/P200000005255?view=educator), 4th ed., sections 2.3, 2.6, and 5.3.
- **Analytic signals.** Marple, [“Computing the discrete-time ‘analytic’ signal via FFT”](https://doi.org/10.1109/78.782222), *IEEE Trans. Signal Processing*, 47(9), 1999.
- **Downconversion.** Lyons, [*Understanding Digital Signal Processing*](https://www.informit.com/store/understanding-digital-signal-processing-9780131089891), 2nd ed., Prentice Hall, 2004, section 8.7. Lyons mixes a real input with no gain. DSPlingo doubles the filtered result.
- **Energy, power, random signals, baseband filtering, and noise.** Proakis and Salehi, [*Digital Communications*](https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html), 5th ed., chapter 2. Section 2.1–4 uses the impulse response envelope and includes $1/2$ in the output equation.
- **Phase noise.** Rubiola and Vernotte, [“The Companion of Enrico’s Chart for Phase Noise and Two-Sample Variances”](https://doi.org/10.1109/TMTT.2023.3238267), *IEEE Trans. Microwave Theory and Techniques*, 71(7), 2023, equation (4). Their $\varphi$ denotes phase in radians ($\theta$ here). Equation (10) converts phase fluctuations in radians to frequency fluctuations in Hz.
- **Quantization.** Widrow, Kollár, and Liu, [“Statistical theory of quantization”](https://doi.org/10.1109/19.492748), *IEEE Trans. Instrumentation and Measurement*, 45(2), 1996.

The dBFS reference power is a DSPlingo convention.

## Defined Terms

| Term | Defined in |
|---|---|
| amplitude-preserving envelope $x_b$ | [DSP-BB-001](#dsp-bb-001) |
| analytic signal $x_a$ | [DSP-BB-002](#dsp-bb-002) |
| bandwidth $B$ | [DSP-FREQ-002](#dsp-freq-002) |
| bit energy $E_b$ | [DSP-NOISE-003](#dsp-noise-003) |
| carrier frequency $f_c$ | [DSP-BB-001](#dsp-bb-001) |
| carrier frequency offset $\Delta f$ | [DSP-BB-007](#dsp-bb-007) |
| carrier phase offset $\phi_0$ | [DSP-BB-007](#dsp-bb-007) |
| correlation sum $r_{yx}[\ell]$ | [DSP-CORR-001](#dsp-corr-001) |
| dB re 1 | [DSP-PWR-004](#dsp-pwr-004) |
| dBFS | [DSP-PWR-005](#dsp-pwr-005) |
| decibel level | [DSP-PWR-004](#dsp-pwr-004) |
| delay $\tau$ | [DSP-DELAY-001](#dsp-delay-001) |
| delay in samples $d$ | [DSP-UNIT-002](#dsp-unit-002) |
| ensemble correlation $R_{yx}[\ell]$ | [DSP-CORR-003](#dsp-corr-003) |
| frequency $f$ | [DSP-UNIT-001](#dsp-unit-001) |
| frequency response $H$ | [DSP-XFRM-001](#dsp-xfrm-001) |
| full-scale amplitude $A_{\mathrm{FS}}$ | [DSP-PWR-005](#dsp-pwr-005) |
| group delay | [DSP-DELAY-002](#dsp-delay-002) |
| I/Q component | [DSP-UNIT-004](#dsp-unit-004) |
| impulse response $h$ | [DSP-XFRM-001](#dsp-xfrm-001) |
| instantaneous frequency $f_{\mathrm{inst}}(t)$ | [DSP-UNIT-001](#dsp-unit-001) |
| lag $\ell$ | [DSP-CORR-001](#dsp-corr-001) |
| normalized frequency $\nu$ | [DSP-UNIT-003](#dsp-unit-003) |
| Nyquist frequency | [DSP-FREQ-001](#dsp-freq-001) |
| Nyquist interval | [DSP-FREQ-001](#dsp-freq-001) |
| observed signal $y$ | [DSP-UNIT-005](#dsp-unit-005) |
| one-sided PSD | [DSP-PWR-003](#dsp-pwr-003) |
| passband noise density $N_0$ | [DSP-NOISE-001](#dsp-noise-001) |
| phase $\phi$ | [DSP-UNIT-001](#dsp-unit-001) |
| phase delay | [DSP-DELAY-002](#dsp-delay-002) |
| phase word | [DSP-FIXED-006](#dsp-fixed-006) |
| power $P$ | [DSP-PWR-002](#dsp-pwr-002) |
| power spectral density | [DSP-PWR-003](#dsp-pwr-003) |
| quantization error | [DSP-FIXED-005](#dsp-fixed-005) |
| quantization step $s$ | [DSP-FIXED-001](#dsp-fixed-001) |
| real passband signal $x_p$ | [DSP-UNIT-005](#dsp-unit-005) |
| reference carrier | [DSP-BB-001](#dsp-bb-001) |
| reference power $P_{\mathrm{ref}}$ | [DSP-PWR-004](#dsp-pwr-004) |
| reference signal $x$ | [DSP-UNIT-005](#dsp-unit-005) |
| sample period $T_s$ | [DSP-UNIT-002](#dsp-unit-002) |
| sample rate $f_s$ | [DSP-UNIT-002](#dsp-unit-002) |
| separated bands | [DSP-FREQ-002](#dsp-freq-002) |
| signal energy | [DSP-PWR-001](#dsp-pwr-001) |
| spectral support | [DSP-FREQ-002](#dsp-freq-002) |
| stored integer $q$ | [DSP-FIXED-001](#dsp-fixed-001) |
| symbol energy $E_s$ | [DSP-NOISE-003](#dsp-noise-003) |
| two-sided PSD | [DSP-PWR-003](#dsp-pwr-003) |
| unit phasor $e^{j2\pi\phi}$ | [DSP-UNIT-004](#dsp-unit-004) |
| unwrapped phase | [DSP-PHASE-001](#dsp-phase-001) |

## Convention Index

| ID | Convention |
|---|---|
| [DSP-UNIT-001](#dsp-unit-001) | Frequency, time, and phase |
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
| [DSP-PHASE-001](#dsp-phase-001) | Wrapped and unwrapped phase |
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
| [DSP-BB-005](#dsp-bb-005) | Delay at a fixed reference carrier |
| [DSP-BB-006](#dsp-bb-006) | Equivalent baseband filter |
| [DSP-BB-007](#dsp-bb-007) | Change of reference carrier |
| [DSP-PWR-001](#dsp-pwr-001) | Signal energy |
| [DSP-PWR-002](#dsp-pwr-002) | Mean-square power |
| [DSP-PWR-003](#dsp-pwr-003) | Power spectral density |
| [DSP-PWR-004](#dsp-pwr-004) | Decibel reference |
| [DSP-PWR-005](#dsp-pwr-005) | Full-scale level |
| [DSP-NOISE-001](#dsp-noise-001) | Passband noise and I/Q component PSDs |
| [DSP-NOISE-002](#dsp-noise-002) | Complex noise variance |
| [DSP-NOISE-003](#dsp-noise-003) | Symbol and bit energy |
| [DSP-NOISE-004](#dsp-noise-004) | Signal-to-noise ratio |
| [DSP-FIXED-001](#dsp-fixed-001) | Integer encoding and scale |
| [DSP-FIXED-002](#dsp-fixed-002) | Full-scale amplitude and representable limits |
| [DSP-FIXED-003](#dsp-fixed-003) | Exact unity |
| [DSP-FIXED-004](#dsp-fixed-004) | Rounding and overflow |
| [DSP-FIXED-005](#dsp-fixed-005) | Quantization error |
| [DSP-FIXED-006](#dsp-fixed-006) | Phase words |
| [DSP-FIXED-007](#dsp-fixed-007) | Rotation without clipping |
