#!/bin/bash
# ci_lint.sh - the lint CI runs, the same steps, in one place.
#
# .github/workflows/lint.yml runs it and .githooks/pre-push runs it, so a push
# is refused for exactly what CI would fail it for.
#
#   bash tools/ci_lint.sh            # from anywhere in the repository
#
# Every step runs; the script fails if any did, and names each that failed.
set -u
root=$(git rev-parse --show-toplevel)
cd "$root" || exit 1
failed=()
step() {
  local name=$1
  shift
  echo "== $name"
  "$@" || failed+=("$name")
}

step "lint ratchet (rubocop)" python3 tools/lint.py

if [ ${#failed[@]} -gt 0 ]; then
  echo "CI LINT RED: ${failed[*]}"
  exit 1
fi
echo "CI LINT GREEN"
