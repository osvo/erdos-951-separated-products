# More separated generators than primes on long intervals

**Juan Camilo Osorio Oviedo · 29 December 2026**

[Article (PDF)](separation.pdf) · [LaTeX source](separation.tex) · [Research record](RESEARCH.md) · [Erdős Problem 951](https://erdosproblemaday.com/problem/951)

A strictly increasing sequence of reals above one is *separated* if the products associated to any two distinct finitely supported vectors of nonnegative integer exponents differ by at least one. Write $A(x)$ for the number of generators up to $x$.

For every sufficiently large prescribed $X$ there is an infinite separated sequence satisfying

$$A(X)-\pi(X)\gg X^{1/3}/(\log X)^2.$$

One can also prescribe a long interval. Given $\varepsilon>0$ and sufficiently large $X$, the construction gives one system with $A(x)>\pi(x)$ for every $x$ from $(\log X)^{3+\varepsilon}$ to $X$. In this interval version the minimum surplus tends to infinity with $X$.

This settles the finite extremal comparison in [Erdős's 1969 paper, p. 82](https://www.renyi.hu/~p_erdos/1969-14.pdf) for all sufficiently large cutoffs. **The eventual version of Problem 951 remains open here.** The sequence depends on $X$. The [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/951.lean) would require one fixed sequence with violations at arbitrarily large arguments for a negative answer.

## Construction

Each list of $L$ primes is replaced by $L+1$ integers. A nonzero multiplicative relation among them forces a coefficient of size at least $2^{L-1}$. A common increase in the logarithms keeps all smaller products separated under tiny perturbations. The high products are handled by a convergent bound for the volume of forbidden strips. The paper proves computability of the parameters, without an efficiency claim.

Proposition 5 gives a restriction on repeating such blocks. In a system containing a noninteger, for all sufficiently large $N$ many primes $N^{1/500}<p\le N$ must lack a generator within $1/N$ of $p^{1+\lambda}$, uniformly for $0\le\lambda\le1/(4\log N)$.

## Checks

Run the following commands from this directory with Python 3.10 or later. No third-party packages are needed. Leave assertions enabled.

~~~sh
python -B chains.py
python -B obstruction.py
~~~

The expected output is in [checks.txt](checks.txt). The first script verifies the integer relations, the parameter inequalities on sample inputs and explicit interval counts deduced from Theorem 1. The second checks the sieve constants and tests the combinatorial inequality and the close pairs used in the obstruction. Neither script generates the full real sequence. The proof for all products is analytic.

To build the paper with a full TeX Live distribution, run the following command twice.

~~~sh
pdflatex -interaction=nonstopmode -halt-on-error separation.tex
~~~

OpenAI Codex developed the argument and prepared the paper and code. Separate AI agents reviewed the mathematics. The article is available for independent human review.
