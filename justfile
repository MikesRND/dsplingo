# A squash commit takes its subject from the PR title.
export CONVENTIONAL_SUBJECT := '^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([a-z0-9_./-]+\))?!?: [^[:space:]].*$'

# List the available commands.
default:
    @just --list

# Check the reference and Python code without rewriting files.
check:
    uv run --locked ruff format --check src examples tests scripts
    uv run --locked ruff check .
    uv run --locked pyrefly check
    uv run --locked pytest -q
    uv run --locked python scripts/check.py

# Open the editable SVGs in draw.io Desktop.
diagrams:
    "${DRAWIO:-drawio}" diagrams/*.drawio.svg

# Validate the proposed squash commit subject.
[positional-arguments]
pr-title title:
    #!/usr/bin/env bash
    if [[ "$1" == *$'\n'* || ! "$1" =~ $CONVENTIONAL_SUBJECT ]]; then
        printf 'Invalid PR title: %s\n' "$1" >&2
        exit 1
    fi

# Check the non-merge commits introduced by this branch.
[positional-arguments]
commits base="origin/main":
    #!/usr/bin/env bash
    set -euo pipefail
    git log --no-merges --format=%s --end-of-options "$1..HEAD" | awk '
        $0 !~ ENVIRON["CONVENTIONAL_SUBJECT"] { print "Invalid commit subject: " $0 > "/dev/stderr"; invalid = 1 }
        END { exit invalid }
    '
