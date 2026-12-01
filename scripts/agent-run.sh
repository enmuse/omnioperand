#!/usr/bin/env bash
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

run_quiet() {
  local label="$1"; shift
  local out rc
  out=$("$@" 2>&1)
  rc=$?
  if [ $rc -ne 0 ]; then
    echo "FAIL [$label] (exit $rc):"
    echo "$out" | tail -n 60
    return $rc
  fi
  return 0
}

cmd="${1:-verify}"
case "$cmd" in
  verify)
    rc=0
    run_quiet "test_site" python3 scripts/test_site.py || rc=$?
    [ $rc -eq 0 ] && run_quiet "npm:test" npm test --silent || rc=$?
    exit $rc
    ;;
  test)
    run_quiet "npm:test" npm test --silent
    ;;
  build)
    run_quiet "generate_calculators" python3 scripts/generate_calculators.py --build-all
    ;;
  clean)
    rm -rf dist build .next .pytest_cache __pycache__ coverage .wrangler/tmp
    ;;
  *)
    echo "Usage: $0 {verify|test|build|clean}" >&2
    exit 2
    ;;
esac
