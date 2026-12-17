# DSPlingo

DSPlingo is an arbitrary set of conventions for expressing and implementing
DSP systems, algorithms, hardware, software, and technical documents.
These are simply the conventions that I have found useful and convenient for
myself over the course of my career and may not suit everyone.
Feedback and suggestions are always welcome.

It establishes shared terminology, notation, units, mathematical conventions,
and reference levels so that independently authored documents
(by both humans and agents) can be interpreted consistently.

Its purpose is to eliminate ambiguity, reduce repeated explanations, and
facilitate agreement between mathematical descriptions and implementations
while preserving engineering design freedom.

It can also be used as a concise, versioned reference for engineers who write, review,
and implement DSP systems, software, hardware, specifications, and technical documents.

**[Read the reference](dsplingo.md)** · [Run the examples](#run-the-examples) · [Change history](CHANGELOG.md)

The 42 conventions cover notation, sampling, bandwidth, Fourier analysis,
phase, delay, convolution, correlation, passband and baseband signals,
reference carriers, power, noise, and fixed point.

## Features, advantages, and benefits

Use these goals to evaluate proposed additions to DSPlingo.

| Feature | Advantage | Benefit |
|---|---|---|
| Common terminology and notation | Terms and symbols carry the same meaning across documents | Less confusion and repeated explanation |
| Explicit units and normalization | Readers can compare quantities on a common scale | Fewer conversion and scaling errors |
| Defined signs and argument order | Engineers know which lag is positive and which signal to conjugate | Fewer implementation and integration errors |
| Explicit reference levels | Amplitude, power, and noise levels have a stated basis for comparison | Fewer unexplained discrepancies |
| Concise conventions with stable IDs | Authors can cite a single definition | Shorter, more focused specifications |
| Versioned reference | Readers can recover the exact definitions an older specification used | Earlier results are easier to reproduce |
| Mappings between alternative conventions | Readers can convert between representations, such as radians and cycles | Easier comparison with textbooks and existing implementations |
| Implementation independence | The same definitions apply across languages, libraries, and hardware | Designers retain their choice of tools and representations |
| Independent numerical checks | Engineers can compare computed results with known values | Sign and scaling errors are easier to isolate |
| References to established DSP literature | Readers can trace definitions to the underlying theory | The reference stays concise without duplicating textbooks |

## Using the reference

Open the [Convention Index](dsplingo.md#convention-index) at the release
you use and copy the link on the ID. Cite the title, ID, and DSPlingo
version. The link survives title changes, and the release preserves the
meaning you cited.

> This specification follows [Correlation lag](dsplingo.md#dsp-corr-001)
> (DSP-CORR-001, DSPlingo v0.2.0). For a copy of an isolated
> pulse delayed by a positive integer number of samples, the correlation
> magnitude peaks at that positive lag.

[Defined Terms](dsplingo.md#defined-terms) links to all 49 terms. Each term
has one meaning, defined in bold within a convention. To adopt the vocabulary,
name the version.

> Terms listed in DSPlingo v0.2.0 Defined Terms have those meanings here.

A document can adopt individual conventions or the entire reference. If a local
choice affects interpretation, state it once and give the conversion where
the two conventions meet.

## Run the examples

Run these from the repository root with [uv](https://docs.astral.sh/uv/)
and Python 3.14 or later.

~~~sh
uv run examples/delay_correlation.py
uv run examples/downconversion.py
uv run examples/fixed_point.py
~~~

- [Delay and correlation](examples/delay_correlation.py) shows how a two-sample
  delay gives a negative phase shift and a positive correlation lag.
- [Downconversion](examples/downconversion.py) shows where the factor of two
  enters and how a [change of reference carrier](dsplingo.md#dsp-bb-007)
  rotates the recovered envelope.
- [Fixed point](examples/fixed_point.py) compares dB re 1 with dBFS,
  then illustrates rounding and signed and unsigned phase words.

With [just](https://just.systems/) installed, run `just check` to check
formatting, lint, types, numerical results, and the reference.

The [`dsplingo` Python package](src/dsplingo/__init__.py) provides `wrap` and
`peak`. Run `uv build` to create a source archive and wheel. The wheel
installs `share/doc/dsplingo/dsplingo.md` and its `diagrams/` directory.
Graphion and Chainfix are development dependencies. The lockfile pins
[Graphion](https://github.com/MikesRND/graphion) to Git because the
[PyPI namesake](https://pypi.org/project/graphion/) is unrelated.

## Contributing

Include a convention when a competent reader could otherwise misinterpret
a symbol, operation, sign, unit, scale, or reference level.

- **Accuracy first.** Preserve the conditions needed to apply a formula.
- **One term, one meaning.** Use a defined term wherever its meaning is intended
  and a distinct term wherever a distinction affects interpretation.
- **Keep it brief.** Define each convention once. Link to sources for theory.
- **Preserve design freedom.** Label preferences and allow alternatives.
- **Keep tools separate.** Put library behavior in examples and tests.
- **Protect citations.** Keep IDs and anchors stable. Record changes by ID.

Keep examples short. Use existing Graphion blocks where possible and give
each new block its own Python file. Annotate inputs when their type matters
and let Pyrefly infer helper return types.

Each `.drawio.svg` is both the editable source and the published figure.
Open it in draw.io (`just diagrams`). Keep the [diagram data embedded](https://www.drawio.com/docs/manual/export/export-to-svg/)
and use automatic appearance with [paired light and dark colors](https://www.drawio.com/docs/manual/editor/appearance/adaptive-colours/).
Check both themes after saving.

### Git workflow

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
for commits and PR titles, for example `fix(phase): preserve the half-open interval`.
Squash each PR into one commit on `main` using the PR title as the subject.
After `v0.1.0`, use a [branch and worktree](AGENTS.md#git-and-pull-requests)
for each change and submit it through a PR.

## Versioning

The first draft is `v0.1.0`. After `v1.0.0`, a change in
meaning increments the major version, a compatible addition increments
the minor version, and an editorial correction increments the patch version.

## License

The reference, drawings, and code are licensed under [Apache-2.0](LICENSE).
