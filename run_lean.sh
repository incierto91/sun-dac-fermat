#!/usr/bin/env bash
# Builds the Lean 4 + Mathlib part (toolchain and Mathlib revision are pinned in lean/).
# First run downloads Mathlib's build cache (several GB); needs elan (https://github.com/leanprover/elan).
set -euo pipefail
cd "$(dirname "$0")/lean"
lake exe cache get || true
lake build
echo "-- axioms used:"
lake env lean AxiomsCheck.lean
if grep -nE "sorry|native_decide|admit" SunD.lean; then echo "FORBIDDEN TOKEN"; exit 1; else echo "no sorry / native_decide / admit"; fi
