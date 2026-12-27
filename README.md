# Erdős #28 — exact capped-prefix maxima for caps 2–5, prefixes for caps 6–7 (partial)

**Status: finite partial result only.** Erdős Problem #28 (Erdős–Turán,
prize $500) asks whether every asymptotic additive basis of order 2 has
unbounded ordered representation function
`r_A(n) = #{(a,b) in A x A : a+b=n}`. This package does **not** solve it
and is **not prize-eligible**.

For a cap `C`, a *cap-C prefix of length N* is a finite set `A` with
`1 <= r_A(n) <= C` for every `n in [0,N]` (elements `>N` are irrelevant and
may be discarded). We determine the maximum prefix length exactly for
`C=2,3,4,5` and give explicit long prefixes for `C=6,7`:

| cap C | prefix N | status |
|---:|---:|---|
| 2 | 5 | exact maximum |
| 3 | 12 | exact maximum |
| 4 | 55 | exact maximum |
| 5 | 69 | exact maximum |
| 6 | 280 | explicit witness, maximality open |
| 7 | 314 | explicit witness, maximality open; NOT a long prefix — see correction below |

Witnesses are in `results.json`. Cap 7 is the largest cap ruled out for an
infinite basis by Borwein–Choi–Chu (limsup at least 8); cap 8 is the first
not ruled out. The author's earlier cap-8 prefix to 846
(github.com/davidbp87-droid/erdos-28-cap8-prefix-846, EPAD-verified
2026-12-26) is prior work by the same author and is not repeated here;
this package is the complementary small-cap table.

## Method and exactness

`search.c` decides membership of `x=0,1,2,...` in order, maintaining ordered
counts `r[]` and pruning only forced violations: excluding `x` requires
`r[x]>=1` (final, since later elements cannot sum to `x`), including `x`
requires no sum `<=N` to exceed the cap. Branch order is heuristic
(penalty + density prior + seeded noise), but for caps 2–5 the search with
target `N = max+1` (6, 13, 56, 70) exhausts all branches (`res=0`), proving
no longer prefix exists; witnesses at `N=max` are explicit. An independent
Python exhaustive DFS (`exact_check.py`, opposite branch order, no heuristic)
reproduces both directions. For caps 6–7 the search is heuristic only
(node budget 2e8 / 1e9, seed 3, parameters `5 20`); no maximality is claimed.

Reproduce witnesses, e.g. cap 7:
`cc -O2 -DCAP=7 -o search search.c -lm && nice -n 10 ./search 314 1000000000 3 5 20`
(the recorded run used `N=10000`, budget 1e9; the witness itself is verified
exactly by `verify.py` regardless of search path).

## Verification

`./run.sh` runs `verify.py` (literal ordered convolution, histograms,
negative controls: cap-1 and truncated-witness controls must fail) and
`exact_check.py` (independent exhaustive DFS). Both pass.

## Prior state / novelty checks (27 December 2026)

- EPAD board (2026-12-26) lists #28 OPEN, prize $500. December 2026 EPAD
  work on #28 includes the author's cap-8 prefix (verified 2026-12-26) and
  logarithmic-density criteria; no small-cap exact prefix table was located.
- OEIS: A066062/A066063 count finite additive 2-bases / smallest basis size,
  not capped representation prefixes. Searches by terms (5,12,55,69) and by
  description on 2026-12-27 located no sequence for maximum cap-C prefix
  length; b-files/Links of the located sequences concern different
  quantities. This is a dated negative search, not a priority proof.
- Zenodo/DataCite and web searches on 2026-12-27 for Erdős #28 capped
  finite prefixes located no cap 2–7 table. If an earlier table exists,
  this should be read as an independent computation with explicit witnesses.
- Known theory declared: Borwein–Choi–Chu (limsup >= 8 for any asymptotic
  basis), so caps <=7 prefixes are necessarily finite; exact maxima for
  caps 2–5 quantify the smallest cases.

## Limitations

Exactness for caps 2–5 rests on exhaustive DFS (two implementations agree);
no formal proof certificate (e.g. DRAT) is included. Caps 6–7 are lower
bounds only. Nothing here bears on whether cap 8 (or any cap) admits an
infinite basis.

## Correction (reviewer note, Erdős Problem a Day review, 2026-12-27, submission 80b3eo: VERIFIED)

The maxima 5, 12, 55, 69 and the cap-6/cap-7 witnesses stand, but the
cap-7 prefix length 314 must not be presented as a long prefix: Table 3
of Borwein, Choi and Chu (2006) gives sets implying a cap-7 prefix of
length at least 328 (reviewer, 2026-12-27; cited here). Our 314 witness
is therefore only an explicit witness below the already-known length,
and any wording above suggesting otherwise is withdrawn. Still
finite/partial, not a complete solution, no prize.
