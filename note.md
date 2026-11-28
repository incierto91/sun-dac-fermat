---
title: "Fermat and Proth primes as obstructions to a limit conjecture of Sun on $a^{k(k-1)/2}$ modulo $m$"
author: "Mauricio Montiel (ORCID 0009-0007-3344-6243)"
date: "28 November 2026 — draft for Zenodo, not peer reviewed"
geometry: margin=2.4cm
fontsize: 11pt
---

**Result.** If $s_a(n)$ denotes the least modulus $m$ for which $a^{k(k-1)/2}$, $1\le k\le n$, are pairwise incongruent, then Sun's conjecture $\lim s_a(n)/n=4$ for *every* integer $|a|>1$ would imply that there are only finitely many Fermat primes (for $a=\pm3$) and only finitely many primes $3\cdot2^e+1$ with $e\equiv1,2 \pmod 4$ (for $a=\pm5$) --- the latter contradicting the standard heuristics. This is a conditional statement, **not** a disproof: a limit cannot be refuted by finitely many values of $n$.

## 1. Setting

Let $T_k=k(k-1)/2$. For an integer $a$ with $|a|>1$ let $s_a(n)$ be the least $m\ge1$ such that $a^{T_1},\dots,a^{T_n}$ are pairwise incongruent mod $m$. Sun conjectured (OEIS A392732 and MathOverflow question 507271, January 2026) that (i) $\lim_{n\to\infty}s_a(n)/n=4$; (ii) if $a\not\equiv\pm3\pmod 8$ then $s_a(n)$ is prime for all $n>|a|+1$; (iii) if $a\equiv\pm3\pmod8$ then infinitely many powers of $2$ occur among the values. We only address (i), through exact values and an elementary mechanism; (ii) and (iii) are not proved here.

## 2. Method

**R (reduction to orders).** If $\gcd(a,m)=1$ then $a^{T_i}\equiv a^{T_j}\pmod m$ iff $T_i\equiv T_j\pmod d$, $d=\operatorname{ord}_m(a)$. Hence the longest collision-free run mod $m$ is $f(\operatorname{ord}_m a)$, where $f(d)$ is the largest $n$ with $T_1,\dots,T_n$ distinct mod $d$. (Formalised in Lean 4/Mathlib.)

**F (formula for $f$).** A collision $T_i\equiv T_j\pmod d$ with $i<j$ means $2d\mid uv$ with $u=j-i$, $v=i+j-1$, where $u<v$ have opposite parity (and every such pair arises). Writing $d=2^\alpha m'$ with $m'$ odd and minimising $u+v$ under $2^{\alpha+1}m'\mid uv$ gives $\min(u+v)=\min_{st=m'}(2^{\alpha+1}s+t)$, hence
$$ f(d)=\tfrac12\Big(\min_{st=m'}\big(2^{\alpha+1}s+t\big)-1\Big). $$
So $f(2^\alpha)=2^\alpha$ and $f(q)=(q+1)/2$ for $q$ an odd prime. (Proved by hand; checked against brute force for all $d\le 20000$.)

**L (generic primes).** If $p\nmid a$ is a prime not of the form $2^e+1$ or $3\cdot2^e+1$, then a collision-free run of length $n$ modulo $p$ forces $p\ge4n-5$. (From $\operatorname{ord}_p a\mid p-1$ and F.) This is where the constant $4$ comes from; for $a\equiv\pm3\pmod 8$ one also has $\operatorname{ord}_{2^e}a=2^{e-2}$, so $s_a(2^{e-2})\le2^e$.

**PF (Fermat primes).** If $p=2^e+1$ is prime, $e\ge2$, and $\left(\frac ap\right)=-1$, then $\operatorname{ord}_pa=2^e$ and $s_a(2^e)=p$, so $s_a(n)/n=1+2^{-e}$ at $n=2^e$. (The lower bound uses that $s_a(2^e)\ge 2^e$ and that modulus $2^e$ itself fails.)

**PP (Proth primes).** If $p=3\cdot2^e+1$ is prime and $\left(\frac ap\right)=-1$, then $\operatorname{ord}_pa\in\{2^e,3\cdot2^e\}$, so $f(\operatorname{ord}_pa)\ge2^e$ and $s_a(2^e)\le p$, i.e. $s_a(n)/n\le3+2^{-e}$ at $n=2^e$.

## 3. Exact values

Exhaustive search over all moduli (up to $4.3n+1000$), carried out with two independent programs (recurrence-based `dips.c`; direct modular exponentiation `verify_pow.c`), plus a literal-definition Python brute force for $n\le150$ and agreement with the OEIS A392732 b-file ($a=2$, $n\le10^4$):

| $n$ | $s_a(n)$ | $a$ | $s_a(n)/n$ |
|:--|:--|:--|:--|
| $33$ | $97=3\cdot2^5+1$ | $5,-5,7,10$ | $2.94$ |
| $65$ | $193=3\cdot2^6+1$ | $5,-5,10$ | $2.97$ |
| $2^{16}$ | $65537=2^{16}+1$ | $3,5,-5,7,10$ | $1.00002$ |
| $2^{18}$ | $786433=3\cdot2^{18}+1$ | $5,-5,10$ | $3.0000$ |

For $a=5$, quadratic reciprocity gives $\left(\frac5p\right)=\left(\frac p5\right)=-1$ for $p=3\cdot2^e+1$ exactly when $e\equiv1,2\pmod4$. The primes $3\cdot2^e+1$ with $e\le4000$ are $e=1,2,5,6,8,12,18,30,36,41,66,189,201,209,276,353,408,438,534,2208,2816,3168,3189,3912$ (a full BPSW scan, matching OEIS A002253); the fifteen with $e\equiv1,2\pmod4$ are $1,2,5,6,18,30,41,66,189,201,209,353,438,534,3189$, and for each of them $5^{(p-1)/2}\equiv-1\pmod p$, which by Proth's theorem certifies simultaneously primality and non-residuosity.

## 4. Conditional conclusion

* If $\lim_n s_a(n)/n=4$ for $a=3$ (or $-3$, $\pm6$), then there are only finitely many Fermat primes. Indeed $3$, $-3$ are non-residues modulo every Fermat prime $F_r$, $r\ge2$ (Pépin), $\pm 6$ for $r\ge3$ (6 is a residue mod $F_2=5$), and PF gives $s_a(2^e)/2^e\to1$ along Fermat primes.
* If $\lim_n s_a(n)/n=4$ for $a=\pm5$, then only finitely many primes $3\cdot2^e+1$ have $e\equiv1,2\pmod 4$. The Bateman--Horn-type heuristic predicts infinitely many such primes (a heuristic, not a theorem); then $\liminf s_5(n)/n\le3$. The same happens for $\pm7$ ($e\equiv2\pmod3$) and $\pm10$ ($e\equiv1,2\pmod4$), by the same computation (checked numerically for $e\le 4000$).

So (i) can only be a statement about $\limsup$ (or about $a$ for which neither family applies, such as perfect squares and $a=\pm2$). We prove no lower bound $s_a(n)\ge(4-\varepsilon)n$: L covers prime moduli only, and composite moduli are not treated. Conditional statements above are all that is claimed.

## 5. Reproducibility

Code, logs and Lean files: <https://github.com/incierto91/sun-dac-fermat> (Zenodo DOI: [https://doi.org/10.5281/zenodo.24634298](https://doi.org/10.5281/zenodo.24634298); concept DOI: [https://doi.org/10.5281/zenodo.24634297](https://doi.org/10.5281/zenodo.24634297)); `run_all.sh` rebuilds every number above with pinned tool versions in about ten CPU-minutes, and `run_lean.sh` checks the Lean part (no `sorry`, no `native_decide`; axioms `propext`, `Classical.choice`, `Quot.sound` for R and `propext` only for the numerical certificates). Companion MathOverflow answer: <https://mathoverflow.net/a/518287>.

## 6. Related literature

The "discriminator" of a sequence --- the least $m$ separating its first $n$ terms --- was introduced by Arnold, Benkoski and McCabe [1] and studied for polynomial sequences by Sun [2,3] (in [2], Theorem 1.2(i), the least modulus for $k(k-1)/2$ is the least power of two $\ge n$) and Bremser--Schumer--Washington [6] for fixed powers. For exponential sequences see Moree--Zumalacárregui [4] and Ciolan--Moree [5]; in [5] Fermat and Mirimanoff primes also play a special role, but for a different sequence, $(3^j-q^*(-1)^j)/4$. I did not find the observation above in these sources, in OEIS A392732/A392775, or in the (unanswered, at the time of writing) MathOverflow question; this is not a guarantee of novelty.

## 7. AI-use declaration

The computations, the Lean verification, the literature search and the first draft of this note were produced with an AI research assistant (Grok Bot) under my direction. I checked the arguments and I am responsible for the content. The bibliographic data were checked against Crossref records; I read the abstracts of [4,5] and the relevant theorems of [2], and did not read [1] and [6] beyond their bibliographic data.

## References

1. S. Arnold, S. Benkoski, B. McCabe, *The discriminator (a simple application of Bertrand's postulate)*, Amer. Math. Monthly **92** (1985), no. 4, 275--277. doi:10.1080/00029890.1985.11971598
2. Z.-W. Sun, *On functions taking only prime values*, J. Number Theory **133** (2013), no. 8, 2794--2812. doi:10.1016/j.jnt.2013.02.003 (arXiv:1202.6589)
3. Z.-W. Sun, *The least modulus for which consecutive polynomial values are distinct*, J. Number Theory **160** (2016), 108--116. doi:10.1016/j.jnt.2015.08.001 (arXiv:1304.5988)
4. P. Moree, E. Zumalacárregui, *Salajan's conjecture on discriminating terms in an exponential sequence*, J. Number Theory **160** (2016), 646--665. doi:10.1016/j.jnt.2015.09.015
5. A. Ciolan, P. Moree, *Browkin's discriminator conjecture*, Colloq. Math. **156** (2019), no. 1, 25--56. doi:10.4064/cm7375-3-2018 (arXiv:1707.02183)
6. P. S. Bremser, P. D. Schumer, L. C. Washington, *A note on the incongruence of consecutive integers to a fixed power*, J. Number Theory **35** (1990), no. 1, 105--108. doi:10.1016/0022-314X(90)90106-2
7. Z.-W. Sun, OEIS A392732, A392775; MathOverflow question 507271 (21 Jan 2026), and the answer https://mathoverflow.net/a/518287.
