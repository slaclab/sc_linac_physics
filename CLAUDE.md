# CLAUDE.md

## Commands

```bash
# Run all tests (coverage is on by default; CI enforces 80%)
pytest

# Run a single test file
pytest tests/test_cli.py -v

# Lint
flake8 . --count --max-complexity=10 --max-line-length=120 --show-source --statistics
black --check .

# Format
black .

# Install for development
pip install -e ".[dev,test]"
```

Set `PYDM_DEFAULT_PROTOCOL=fake` to run UI code without live EPICS hardware.
Run these in the env you installed into. `No module named pytest` means the
wrong env, not a missing dependency.

## Documentation

Full documentation lives in [`docs/`](docs/index.md).

**Explainer vs. docs page.** An app's "how it works and why" lives in one
place: an explainer in `docs/explainers/` (e.g. `auto_tune.md`), with data
flow, decisions, caveats and `CHECK:` questions, each claim cited. The docs
page stays a short reference: the command, paths, how to add data, a file
list, and a link to the explainer. Why: two copies drift, and only cited text
is checked by `tests/docs/test_citations.py`. Apps without an explainer keep
their full page.

Interactive parts of an explainer are small `.html` widgets in
`docs/explainers/widgets/`, each linked on a line of its own.

## Architecture and testing

@AGENTS.md

## Scope and shipping

### Split at planning time, not review time

Before starting a piece of work, state how it will be split into PRs. If it
can't be a sequence of independently mergeable changes, say so and why.

Aim for **under 400 changed lines** excluding tests and generated files. Past
~800, split it. Mechanical changes (renames, formatting, generated code) are
exempt but go in their own PR, never mixed with logic. If a change grows past
the target mid-work, stop and propose a split.

### Branches and stacked PRs

Push branches to `slaclab/sc_linac_physics` (the `upstream` remote), not a
fork: GitHub can only stack PRs on branches in the same repo.

Open a stack with `gh stack submit --remote upstream --open`, or link existing
PRs with `gh stack link --remote upstream --open <PR>...` (install with
`gh extension install github/gh-stack`). Without `--open` they open as drafts.
A PR in a stack merges only together with everything below it, and only with a
straight history: rebase onto `main`, don't merge `main` in. Auto-merge doesn't
work on stacked PRs.

### Flag operator-visible changes

If a change alters what a user sees or how an application behaves by default —
new or reordered UI, changed defaults, renamed commands, altered PV usage,
different launch behavior — say so under `## Operator-visible` in the PR, in
one or two plain sentences. These get a note to `#srf-software` on release.
Fill in the PR template sections rather than deleting them.

### Show UI changes

A PR that changes what a display or dialog shows, or how it responds to a
click, puts before/after images under `## Screenshots`. Use a still for
layout, text, colors and popups. Use a short GIF when the change is a
sequence: what happens after a click, progress, a state that changes over time.

Capture the real widget, not a mock-up. With `PYDM_DEFAULT_PROTOCOL=fake` and
`QT_QPA_PLATFORM=offscreen`, build the widget, patch out EPICS, and call
`widget.grab().save("after.png")`. For "before", run the same script against
`upstream/main`:

```bash
mkdir -p before && git archive upstream/main src | tar -x -C before/
```

An offscreen grab has no title bar; put a dialog in a `QMdiSubWindow` to keep
its title. For a GIF, grab frames on a `QTimer` and join them with Pillow.

`gh` cannot upload images. Either drag them into the PR description on GitHub,
or push them to a `pr-screenshots` branch on your fork and link the
`raw.githubusercontent.com` URL.

### Record decisions with reasoning

When choosing between real alternatives (reuse vs. reimplement, staging a
rollout, deferring a migration), write down why, not just the outcome. A
comment at the decision point is enough for small calls; architectural ones go
in `docs/`.

## Writing for reviewers

Three kinds of reader see this work (`.github/CODEOWNERS` maps areas to
reviewers):

- **Software experts** read the design: structure, phase sequencing,
  threading, persistence.
- **Machine experts** read what the code commands the hardware to do, and how
  it derives the numbers people act on.
- **Operators** read only the `## Operator-visible` note and the release note.

### Say what the code does. Do not explain what the hardware does.

This is the rule that matters most. Every written review comment on #284 and
#288 corrected a hardware explanation, not the code — e.g. "there is no active microphonics
compensation, only slow drift feedback." Fluent wrong physics costs the
reviewer a fact-check instead of a read.

**Derivable from this repo — assert it.** Which PV is written, in what units,
order and value; what the code branches on; where a constant lives. Make PV
writes readable without tracing layers of indirection.

**A fact about the physical machine — cite it or flag it.** Why the hardware
behaves that way, feedback bandwidths, the order of physical events the code
doesn't control. Point at an in-repo source, or write it as a question:

```python
# CHECK: is DF_COLD recorded before the stepper moves, or after?
```

Reviewers grep `CHECK:` and clear them in one pass.

Also:

- **State hardware assumptions as assumptions** (tuner behavior, limit
  switches, piezo state, frequency response): name them and where they're
  relied on.
- **Cite the arithmetic** in `q0/`, `quench_processing/`, `microphonics/`: the
  relationship and where constants came from. A silent change to a fit is a
  silent change to a physics conclusion.
- **Flag anything that changes what the machine does**, even if it looks
  cosmetic: reordered writes, changed defaults, adjusted timeouts.
- `applications/rf_commissioning/` is single-maintainer. Favor explicit naming
  and docstrings on phase logic over compact code.

### How to write it

Applies to PR descriptions, docs, comments and chat. Aim at what you'd type in
Slack, not a technical report.

- **Budgets.** *What this changes*: 60 words. Each recorded decision: 80. More
  than that usually means the PR is too big.
- **Lead with the verdict.** "CI PR, no code touched." Short sentences. Hedge
  honestly ("my best guess is").
- **Short is not shorthand.** Machine experts read Python but don't build web
  services. Write whole sentences; avoid software jargon ("a 200",
  "contract"); don't write "same as `_foo`" without saying what `_foo` does.
  Test: could a machine expert follow it without opening another file?
- **Use names from the code, not prose jargon.** Cavity, detune, SSA,
  `NSTEPS_COLD` are fine — the reader can grep them. Orthogonal, idempotent,
  invariant are not.
- **Cut on sight:** restating the diff, long defenses of rejected options,
  detail nobody will act on, empty template headings.

## Conventions

- Black 80-character line length; Flake8 allows up to 120 (intentional).
- Releases use conventional commits (`feat`, `fix`, `perf`, `refactor`) and are published to GitHub Releases (not PyPI) via `python-semantic-release`.
- Packaged data (`.ui` files, `faults.csv`, Q0 calibration/example data) must be listed in `pyproject.toml` under `[tool.setuptools.package-data]` — CI verifies the built wheel contains them.
