# homebrew-tap

```bash
brew install ngavrish/tap/where-are-we
```

[where-are-we](https://github.com/ngavrish/where-are-we) — index a codebase into
a map an agent can read instead of grepping.

## Lint

One script, `tools/ci_lint.sh`, is what CI (`.github/workflows/lint.yml`) and the
pre-push hook (`.githooks/pre-push`) both run: `rubocop` over the tracked Ruby
(`.rubocop.yml`) as a ratchet (`tools/lint.py`, counts per cop in
`lint-baseline.json`: debt can be paid, never taken on;
`python3 tools/lint.py --baseline` locks a gain in). There is no skip variable.

Enable the hook once per clone: `git config core.hooksPath .githooks`
(needs `rubocop` on PATH).
