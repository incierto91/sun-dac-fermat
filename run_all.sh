#!/usr/bin/env bash
# Rebuilds every number quoted in the MathOverflow answer / note from scratch.
# Needs: gcc (tested 14.2.0, OpenMP), python3 (tested 3.13.5), network for pip and (optionally) OEIS b-files.
# Usage: ./run_all.sh            (THREADS=2 by default; ~10 CPU-minutes in total)
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS="${THREADS:-2}"
mkdir -p build logs data
echo "== versions"; gcc --version | head -1; python3 --version
python3 -m venv .venv && .venv/bin/pip -q install -r requirements.txt
PY=.venv/bin/python; $PY -c "import gmpy2,sympy;print('gmpy2',gmpy2.version(),'sympy',sympy.__version__)"
echo "== OEIS b-files (A392732, A002253; used only for cross-checks)"
curl -sfL -m 60 https://oeis.org/A392732/b392732.txt -o data/b392732.txt || echo "  A392732 b-file unavailable"
curl -sfL -m 60 https://oeis.org/A002253/b002253.txt -o data/b002253.txt || echo "  A002253 b-file unavailable"
echo "== build C"; gcc -O2 -fopenmp -o build/dips src/dips.c; gcc -O2 -fopenmp -o build/verify_pow src/verify_pow.c
echo "== dips (exhaustive search over m <= 4.3 N + 1000, N = 262200)"
: > logs/log_dips.txt
for c in 3 7 5 -5 10; do
  Q="16 33 65 256 65536"; [ $c = 5 ] || [ $c = -5 ] || [ $c = 3 ] || [ $c = 7 ] || Q="$Q 262145"
  [ $c = 3 ] || [ $c = 7 ] || Q="$Q 262144"
  nice ./build/dips $c 262200 3.5 4.3 $Q >> logs/log_dips.txt
done
echo "== verify_pow (independent implementation)"
: > logs/log_verify_pow.txt
for c in 3 7; do nice ./build/verify_pow $c 65537 65536 16 33 65 256 65536 >> logs/log_verify_pow.txt; done
for c in 5 -5; do nice ./build/verify_pow $c 786433 262145 16 33 65 256 65536 262144 >> logs/log_verify_pow.txt; done
nice ./build/verify_pow 10 786433 262145 16 33 65 256 65536 262144 262145 >> logs/log_verify_pow.txt
echo "== python checks"
$PY py/f_check.py        | tee logs/log_f_check.txt
$PY py/check_L_P2.py     | tee logs/log_check_L_P2.txt
$PY py/proth_cert.py     | tee logs/log_proth_cert.txt
$PY py/brute_small.py    | tee logs/log_brute_small.txt
$PY py/compare_bfile.py  | tee logs/log_compare_bfile.txt
$PY py/check_table.py    | tee logs/log_check_table.txt
echo "ALL CHECKS PASSED"
