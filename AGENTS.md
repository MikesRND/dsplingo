# Working on DSPlingo

The [reference](dsplingo.md) is the main product. The [README](README.md)
defines the purpose, scope, and citation format. The Python package ships
the reference and drawings alongside the helpers needed by the examples.

## Editing the reference

- Add a convention when its absence could change the interpretation of a
  symbol, operation, sign, unit, scale, or reference level. State conditions
  precisely. Label preferences and leave implementation choices open.
- Define each convention once. Keep derivations in the cited literature.
  Cite scholarly sources such as textbooks and peer-reviewed papers, not
  course materials or vendor notes. Verify each source and identify
  differences in units or normalization.
- Give each defined term and each symbol one meaning throughout DSPlingo. Use
  that term whenever that meaning is intended. Introduce a distinct term
  whenever a distinction affects interpretation. Explicitly scoped local
  indices may repeat.
- Put a term in bold once, where its convention defines it, with any symbol
  directly after it. Add it to the alphabetical Defined Terms index by hand.
  Use italics for other emphasis. Apply the same vocabulary to the README,
  examples, tests, and drawings.
- Link to another convention when its conditions, sign, normalization, or
  reference level are necessary to interpret the current one.
- Make prose and equations agree independently. A reader following the stated
  operations must obtain the result of the equation, including its sign,
  scaling, and normalization.
- Put a permanent lowercase anchor above each descriptive `###` heading.
  Keep IDs out of headings. Update the Convention Index by hand in reading
  order, matching each heading exactly. Never reuse an ID.
- Record changes to conventions by ID in [CHANGELOG.md](CHANGELOG.md).
  Aim for 2,000 words in the reference, excluding the Defined Terms and
  Convention Index sections. The limit is 3,000.
- Use Markdown, Marp for slides, and one editable `.drawio.svg` per drawing.
  Check the light and dark appearances. Keep `/plan/` local and untracked.

## Local references

Keep local copies in the main checkout under `references/textbooks/` and
`references/papers/`. From any linked worktree, look there before downloading
another copy. The first worktree listed by Git is the main checkout.

~~~sh
main_checkout=$(git worktree list --porcelain | sed -n '1s/^worktree //p')
references="$main_checkout/references"
~~~

Check the edition and equation number against the original. Keep this
optional library out of Git and release packages. Published citations must
work without local files.

## Development

- Use uv, Ruff, Pyrefly, and pytest. Keep examples short. Give each new
  Graphion block its own file and preserve support for multiple sample types.
- Keep library behavior in examples and tests. Cite convention IDs in test
  docstrings and use independent numerical expectations.
- Run `just check` before submitting changes and run affected examples with
  `uv run examples/<name>.py`. For packaging changes, run `uv build` and
  verify the wheel contains the reference and its linked diagrams.

## Git and pull requests

Before the first release (`v0.1.0`), local development may use `main`.
Afterward, use a short-lived branch and a separate worktree for each change.
This example starts a documentation change from the latest `origin/main`.

~~~sh
git fetch origin
git worktree add --no-track -b docs/phase ../dsplingo-phase origin/main
cd ../dsplingo-phase
~~~

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
for commit subjects and PR titles. Use an imperative summary and an optional
scope. Use `docs` for editorial changes, `feat` for additions, and `fix` for
corrections. Mark breaking changes with `!` in the title so the marker
survives the squash. Explain any change in meaning and list affected IDs
in the PR. Check both the commits and the proposed title before submission.

~~~sh
just commits origin/main
just pr-title 'docs(phase): clarify the wrapping interval'
~~~

Target `main`. On GitHub, [enable only squash merging](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/configuring-commit-squashing-for-pull-requests)
and select the PR title as the default commit message. Require PRs for
`main` after the first release. Keep tags and publication subject to owner
approval.
