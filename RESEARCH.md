# Research record for Erdős 951

## Question and scope

The [problem page](https://erdosproblemaday.com/problem/951) and the [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/951.lean) ask whether for every separated system there is a threshold, allowed to depend on the system, beyond which its number of generators is at most the number of primes.

This paper rules out a threshold uniform in the system, even with a growing additive allowance. For every sufficiently large prescribed cutoff it gives an infinite system with more generators up to that cutoff than primes. It also gives violations at every point of a prescribed long interval. All exponent vectors are covered. The construction depends on the chosen endpoint, so it leaves the eventual question open.

## Sources checked on 29 December 2026

- [Erdős 1969, p. 82](https://www.renyi.hu/~p_erdos/1969-14.pdf) poses the finite maximum question at the end of the paper. The size cutoff is implicit in that passage. [Erdős 1977, p. 68](https://www.renyi.hu/~p_erdos/1977-27.pdf) and [Erdős 1980, pp. 103–104](https://www.renyi.hu/~p_erdos/1980-03.pdf) give versions involving the generator counting function.
- [Erdős Problem a Day, report 951](https://erdosproblemaday.com/report/951) discusses earlier counterexamples and the extension lemma. See also the [earlier note credited to Price](https://erdosproblems.ai/wiki/library/number_theory/price_2026_counterexample_prime_counting_bound_one_separated_semigroups), [Sothanaphan's logarithmic box criterion](https://erdosproblems.ai/wiki/library/number_theory/sothanaphan_2026_probabilistic_box_certification_one_separated_semigroups) and [bounds for seven to twelve generators](https://erdosproblemaday.com/submission/4z47nw). We use the existing idea of a box with a sum of volumes for high products. The integer chains and the common logarithmic increase give boxes in growing dimension.
- [Davis's totally real fields result](https://itsdavis.com/solved-conjectures/results/erdos-951-shapiro/uniform/) studies families with restrictions on conjugates. [Yi Yu's logarithmic discrepancy result](https://aixiv.online/abs/2612.01363) concerns the counting function of generalized integers with finite changes to the primes. The separation condition and the function counted here are different.
- This is a bounded literature search. Priority is open to external checking.

## Development and tests

1. In the integer problem prime valuation vectors give the upper bound. Requiring independence only for short relations suggested a chain with multiplicities that double.
2. The integer chain by itself has a collision. Stretching the logarithms preserves order and gives enough slack to perturb the chain without damaging any comparison of small products. At large logarithmic heights the forbidden strips have small total volume.
3. The perturbations and the extension can be selected by a computable nested-box procedure. Its complexity could be enormous. No large list of numerical real coordinates was generated.
4. Extending a finite counterexample just by appending ordinary primes fails. The proof of Proposition 5 gives a quantitative obstruction even for approximate powers of primes. It uses rational approximation and a two-residue combinatorial sieve.
5. The two Python programs record finite consistency checks. The asymptotic estimates and universal separation come from the proof.

For example, Theorem 1 with $M=10^{15}$ and $Y=10000$ uses four full lists of length 300, so the same system exceeds $\pi(x)$ by at least three throughout $[10^{12}+1,10^{15}+1]$.

## Review and open step

The first adversarial AI review checked the prescribed-cutoff construction. It distinguished existence from an explicit choice and identified the quantifier gap in passing to a single system. The revised paper gives effective parameter selection and an explicit interval statement. Two further independent AI reviews checked the revised source, including the tail estimates, the sieve and its uniformity. They found no unresolved mathematical objection to the stated partial results. Human review is still needed.

The remaining negative direction would require simultaneous violations for unbounded cutoffs while retaining every previous generator. The proof of Proposition 5 excludes keeping full blocks uniformly close to a common small power of the primes. A new construction would need to control products involving earlier real generators while substantially changing the positions of later ones.
