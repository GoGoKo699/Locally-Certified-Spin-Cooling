# Matching a Hermite tail bound with an integer shell

## A dimension threshold

Let σ²=p(1−p), and choose ηₙ=n^(−1/3). Define two weights by rounding n(q−ηₙ) down and n(q+ηₙ) up, denoted k₋ and k₊. Both fractions approach q. The binomial coefficient at an integer k has base-two logarithm n h(k/n)+O(log n) uniformly near q, by Stirling's formula. Since h′(q)>0, the entropy change of order nηₙ dominates both roundoff and logarithmic errors. Write a = k₋ and b = k₊. Then

```math
\sum_{k=0}^{a}\binom{n}{k}\le 2^{n-m},\qquad
\frac{2^{n-m}}{\binom{n}{b}}\longrightarrow 0 .
```

For the first inequality use that the largest summand is the final one and the number of summands is at most n+1. The second ratio decays exponentially in nηₙ. Consequently every string up to k₋ can be cooled by the stated permutation. Conversely the maximally mixed state on the k₊ shell has success at most the displayed ratio under **any** unitary. The overlap of the rotated shell projector with Π is at most the rank of Π.

## What the local tests fix

Consider the computational-basis distribution of ρ, with occupation bits Xᵢ, sum W and standardized sum Z=(W−np)/(σ√n). Distinct products of at most 2r bits have expectations equal to the corresponding powers of p. Expanding powers and reducing repeated indices by Xᵢ²=Xᵢ shows that all moments of Z through 2r coincide exactly with those of the standardized binomial.

These moments converge to the corresponding moments of a standard normal G. For a direct proof expand the centered sum into products of centered independent bits. Any singleton index gives zero. The leading terms in an even power arise from pairings of distinct indices, each contributing the product of variances. The normalization cancels that product and leaves the number of pairings. The odd normalized moments vanish by the strictly smaller count of distinct indices.

The permutation's transported success projector is diagonal, so these classical observations suffice even for coherent inputs. We need no physical dephasing step.

## Upper bound from a monic square

Let Hᵣ be the monic probabilists' Hermite polynomial of degree r. With φ the standard normal density its defining relation is

```math
H_r(z)\phi(z)=(-1)^r\phi^{(r)}(z).
```

Integrating by parts r times shows orthogonality to lower powers and gives E[Hᵣ(G)²]=r! from the leading term. Moment matching therefore gives E[Hᵣ(Z)²]=r!+o(1). This monic square improves the raw even moment for r≥2. As a monic polynomial of even degree its square increases sufficiently far to the right. With t₋=(k₋−np)/(σ√n), permutation failure is bounded by

```math
\Pr(W>k_-)\le
\frac{\mathbb E[H_r(Z)^2]}{H_r(t_-)^2}
=\left[r!\left(\frac{\sigma}{q-p}\right)^{2r}+o(1)\right]n^{-r}.
```

Both threshold positions yield the same limiting coefficient because their fractions approach the same q.

## Realizing the obstruction without approximate marginals

Fix any 0<δ<1 and put a mass uₙ on the k₊ shell with

```math
u_n=(1-\delta)r!\left(\frac{\sigma}{q-p}\right)^{2r}n^{-r}.
```

Write z₊ for its standardized weight. Subtract its moment contributions uₙ z₊ʲ from the standardized binomial moments for j=0 through 2r. The residual target vector converges to the Gaussian moments except at order 2r, where the limit is reduced by (1−δ)r!. The zeroth entry at finite n is 1−uₙ. We now construct **positive weights at actual integer occupations** satisfying every one of these residual equations.

### Two adjacent Gaussian quadratures

Let Qₖ be the probability rule on the k distinct real roots of Hₖ integrating all polynomials through degree 2k−1 against the standard normal. For clarity, orthogonality implies the roots are simple and real. Otherwise multiplying Hₖ by the product over its real sign-changing roots gives a polynomial of fixed sign with a nonzero integral, contradicting orthogonality of Hₖ to that lower-degree product. Integrate the degree k−1 Lagrange interpolants at the roots to define weights. Dividing a polynomial of degree at most 2k−1 by Hₖ leaves an interpolated remainder and an orthogonal multiple, proving exactness. Applying exactness to the square of each Lagrange basis polynomial proves strict positivity.

Qᵣ misses precisely r! at degree 2r, since z raised to 2r minus Hᵣ² has degree below 2r and Hᵣ vanishes on the nodes. In contrast Qᵣ₊₁ is exact through that degree. Thus (1−δ)Qᵣ+δQᵣ₊₁ realizes the limit vector. Its 2r+1 nodes are distinct because consecutive monic Hermites satisfy

```math
H_{k+1}(z)=zH_k(z)-kH_{k-1}(z),\qquad H_0=1,\quad H_1=z ,
```

as follows by differentiating the defining relation. A common root would propagate down to the constant polynomial. This supplies a strictly positive, square, invertible interpolation system.

### Round the nodes, solve again

For each of those fixed real nodes a, round np+σ√n a to a nearest integer. For large n these weights are distinct, in [0,n], and separated from k₊. Their standardized values tend to the original nodes. Form the square matrix whose column at each rounded node is the vector of standardized powers zero through 2r. It converges to the invertible Vandermonde matrix above. Solve this finite matrix system against the **exact residual target** at that n. Continuity of inversion gives convergence of the weights to the strictly positive combined quadrature weights. Hence every weight is positive for all sufficiently large n. The zeroth equation normalizes the full distribution including uₙ. Rounding nodes while leaving their probabilities unchanged would generally fail the promise.

### Convert the distribution to a state

Conditional on a chosen weight, mix uniformly over all bit strings of that weight. For a pattern with a ones and b zeros at specified distinct sites its probability is

```math
\frac{\mathbb E[(W)_a(n-W)_b]}{(n)_{a+b}},
\qquad (t)_k=t(t-1)\cdots(t-k+1).
```

The numerator uses moments of degree at most a+b. For a+b≤2r the value is therefore exactly pᵃ(1−p)ᵇ by comparison with a binomial input. The constructed state is diagonal, so these probabilities certify the full reduced matrices.

The hot shell alone causes failure at least uₙ times one minus the rank ratio. Taking the lower limit of nʳ times that bound, then sending δ down to zero, matches the upper coefficient. The order of limits keeps all quadrature weights strictly positive while rounding. This argument uses fixed r, fixed p and a fixed strict rate gap. It does not supply a growing-order or near-capacity law.

[Model and theorem](README.md) · [Verification](../verification/README.md)
