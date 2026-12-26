# Erdős #784 — exact small-sieve minima H_C(n), C=1,2

H_C(n)=min over A subset of {2,...,n} with sum_{a in A} 1/a<=C of
#{m<=n: no a in A divides m}. Problem #784 is resolved: positive for
0<C<=1 (Ruzsa; H_1(x) asymp x/log x, Saias), negative for C>1 (Ruzsa;
Weingartner 2025 sharp order). 1 is excluded from A (otherwise trivial).
This package does not reprove that.

## Claim (exact, finite)
`results.csv`: H_1(n) exactly for 2<=n<=43 (values 1,1,1,2,...,6 at
n=29..40, 7 at n=41,42,43), each with an attaining set A; and H_2(n)=1
for 2<=n<=42 with explicit A covering every m=2..n at reciprocal cost<=2
(1 is always unsieved, so 1 is optimal). No claim beyond these n.

## Method / verification
`main.py`: branch-and-bound over a=2..n with exact Fraction costs, suffix
coverable-set bound, greedy incumbents. `verify.py`: checks every example
(cost, coverage, 1 not in A) and brute-forces all subsets for n<=18,
agreeing for C=1,2. Negative control: A={1} is excluded by construction.
Run: `nice -n 10 python3 main.py 43 1` (slow, minutes under throttling),
`nice -n 10 python3 verify.py`.

## Novelty check (2026-12-26, bounded search, not priority proof)
No erdosproblemaday submission and no December 2026 Zenodo/DataCite record
for #784 located; OEIS field N/A, no sequence for H_C(n) located in topic
searches. Prior work declared above, plus a December 2026 Lean
formalisation claim (19 Dec 2026) found in search.
