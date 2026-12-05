# Fermat and Proth primes as obstructions to Sun's limit conjecture for $a^{k(k-1)/2}$ mod $m$

Mauricio Montiel, Independent researcher · ORCID [0009-0007-3344-6243](https://orcid.org/0009-0007-3344-6243)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24634298.svg)](https://doi.org/10.5281/zenodo.24634298) · Preprint and code: <https://doi.org/10.5281/zenodo.24634298> (all versions: <https://doi.org/10.5281/zenodo.24634297>) · License: MIT (code), CC BY 4.0 (text)

**How to cite.** Montiel, M. (2026). *Fermat and Proth primes as obstructions to Sun's limit conjecture for a^{k(k-1)/2} modulo m* [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.24634298

**Result.** Let $s_a(n)$ be the least $m$ such that $a^{k(k-1)/2}$ ($1\le k\le n$) are pairwise incongruent mod $m$. Sun's conjecture $\lim s_a(n)/n=4$ for *every* $|a|>1$ would imply that there are only finitely many Fermat primes (take $a=\pm3$) and only finitely many primes $3\cdot2^e+1$ with $e\equiv1,2\pmod 4$ (take $a=\pm5$), the latter against the standard heuristics. This is conditional: it is **not** a disproof, since a limit cannot be refuted by finitely many $n$.

Companion MathOverflow answer: <https://mathoverflow.net/a/518287> (to Sun's question [507271](https://mathoverflow.net/q/507271); OEIS [A392732](https://oeis.org/A392732), [A392775](https://oeis.org/A392775)). A 3-page write-up is in [`note.pdf`](note.pdf) / [`note.md`](note.md).

## Method

1. **Reduction to orders** (Lean-verified): for $\gcd(a,m)=1$, $a^{T_i}\equiv a^{T_j}\pmod m \iff T_i\equiv T_j \pmod{\operatorname{ord}_m a}$, with $T_k=k(k-1)/2$.
2. **Closed formula** for the longest run of distinct $T_k$ mod $d=2^\alpha m'$: $f(d)=\tfrac12(\min_{st=m'}(2^{\alpha+1}s+t)-1)$.
3. **Dips.** If $p=2^e+1$ is prime and $(a/p)=-1$ then $s_a(2^e)=p$ (ratio $\approx1$); if $p=3\cdot2^e+1$ is prime and $(a/p)=-1$ then $s_a(2^e)\le p$ (ratio $\le3+2^{-e}$). For other primes, a run of length $n$ forces $p\ge4n-5$.

## Key values (exhaustive over all moduli, two independent programs)

| $n$ | $s_a(n)$ | $a$ | ratio |
|---|---|---|---|
| 33 | 97 = 3·2⁵+1 | 5, −5, 7, 10 | 2.94 |
| 65 | 193 = 3·2⁶+1 | 5, −5, 10 | 2.97 |
| 2¹⁶ | 65537 = 2¹⁶+1 | 3, 5, −5, 7, 10 | 1.00002 |
| 2¹⁸ | 786433 = 3·2¹⁸+1 | 5, −5, 10 | 3.0000 |

For $a=5$, $(5/p)=-1$ for $p=3\cdot2^e+1$ iff $e\equiv1,2\pmod 4$; the 15 such primes with $e\le4000$ (e = 1, 2, 5, 6, 18, 30, 41, 66, 189, 201, 209, 353, 438, 534, 3189) are certified by $5^{(p-1)/2}\equiv-1\pmod p$ (Proth).

## Conditional conclusion

* (i) for $a=\pm3$ ⟹ finitely many Fermat primes (Pépin: $\pm3$ are non-residues mod every $F_r$, $r\ge2$).
* (i) for $a=\pm5$ ⟹ finitely many primes $3\cdot2^e+1$ with $e\equiv1,2\pmod4$. Standard heuristics (not a theorem) predict infinitely many, giving $\liminf s_5(n)/n\le3$.
* Not claimed: any lower bound $s_a(n)\ge(4-\varepsilon)n$ (composite moduli are not treated), nor anything on Sun's parts (ii), (iii).

## Reproduce

```bash
./run_all.sh      # ~10 CPU-minutes (THREADS=2 by default); builds the C code, creates .venv from requirements.txt,
                  # reruns every number in the table and ends with "ALL CHECKS PASSED"
./run_lean.sh     # Lean 4 + Mathlib part (needs elan; first run downloads Mathlib's cache)
```

Pinned: gcc 14.2.0 (OpenMP), Python 3.13.5, gmpy2 2.3.2, sympy 1.14.0, mpmath 1.3.0; Lean `v4.37.0-rc1` with Mathlib `v4.37.0-rc1` (`lean/lean-toolchain`, `lean/lake-manifest.json`).

| Path | Content |
|---|---|
| `src/dips.c` | exhaustive $D(c,n)$ (multiplicative recurrence) |
| `src/verify_pow.c` | independent implementation (direct modular exponentiation) |
| `py/f_check.py` | formula F vs brute force, $d\le20000$ |
| `py/check_L_P2.py` | claims L (primes $<30000$) and the 2-adic claim |
| `py/proth_cert.py` | BPSW scan of $3\cdot2^a+1$, Proth certificates for base 5, residuosity vs $a \bmod 4$ |
| `py/brute_small.py` | literal-definition brute force vs `dips`, $n\le150$ |
| `py/compare_bfile.py` | `dips` vs OEIS A392732 b-file, $n\le10^4$ |
| `py/check_table.py` | asserts every entry of the table from both programs |
| `lean/SunD.lean` | reduction lemma + certificates $D(5,33)=97$, $D(5,65)=193$, $D(7,33)=97$, $D(3,16)=17$, $D(5,256)=257$ |
| `logs/` | outputs of one complete clean run (`run_all.sh`, Lean build) |

OEIS b-files are downloaded at run time (not redistributed; OEIS content is CC BY-NC 4.0).

## License and citation

- Code: MIT. Text (README, note): CC BY 4.0. See `LICENSE`, `LICENSES/`.
- To cite, use `CITATION.cff` (GitHub's "Cite this repository") or the Zenodo record below.

## Declarations

AI tools were used for the computations, the Lean verification, the literature search and the first drafts of this README, the note and the MathOverflow answer. The author directed the work, checked the arguments and takes full responsibility for the content.
