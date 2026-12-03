# Generating symmetric groups with three prefix reversals

Fix $k\ge2$. For $n>k+1$, count the middle lengths $k<m<n$ for which the prefix reversals of lengths $k,m,n$ generate $S_n$. The manuscript proves that the maximum over $n$ is **$k+1$ for even $k$** and **$(k+1)/2$ for odd $k$**. Infinitely many prime degrees attain it. The paper also gives a large-prime generation criterion and the relative density of maximizers among primes $3\bmod 4$.

[Three-page proof](prefix-reversal-proof.pdf) · [LaTeX](prefix-reversal-proof.tex)

Blanco et al. pose this fixed-$k$ extremal problem as Conjecture 5. Lei et al. give relevant necessary conditions. A separate public refutation concerns Conjecture 1 of the same paper, which counts **all** generating pairs at a given degree. [Original conjectures](https://doi.org/10.46298/dmtcs.16975) · [Lei et al.](https://arxiv.org/abs/2610.30892) · [Public proof for Conjecture 1](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S0/CayleyGrowth/PrefixReversalTripleCountRefutation.html)

Run `python3 p83_example.py` for the degree-83 certificate using the standard library. Run `python3 check.py` with SymPy installed for exact small group-order and orbit checks. The general proof is independent of these enumerations.

These are research notes developed with OpenAI ChatGPT/Codex. The mathematical arguments and finite computations are provided for independent review.
