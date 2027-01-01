# When thermal marginal tests certify only polynomial cooling reliability

## What is certified

Take n equal-gap spins with local ground and excited states labeled 0 and 1. Fix 0 < p < 1/2, a positive integer r independent of n and a positive rate R < 1−h(p), where h is binary entropy in bits. Put m=⌊Rn⌋. Every reduction on 2r distinct spins equals the tensor power of the one-spin state with diagonal (1−p,p). For n≥2r this implies the same promise for every smaller subset. These are exact state promises. Estimating all the reductions to finite accuracy is a different task.

An arbitrary closed unitary acts on the n spins. Supply no extra clean spin, heat bath, reset, measurement feedback or postselection. Work can be supplied and the unitary need not conserve excitation number. Test whether the first m output spins are simultaneously in the all-zero state. If Π is the projector onto that event, its rank is 2 raised to n−m. Let the unknown input ρ range over every promised density operator, including those with global coherence.

## Minimax theorem

The optimal worst-case failure satisfies

```math
E_n=\inf_U\sup_\rho\left[1-\mathrm{Tr}(\Pi U\rho U^\dagger)\right].
```

Let q be the unique root of h(q) = 1 − R between p and 1/2. Then

```math
\lim_{n\to\infty}n^r E_n = r!\left(\frac{p(1-p)}{(q-p)^2}\right)^r.
```

The same limit holds if one first fixes the input and then allows the unitary to depend on it, taking the worst such input. Indeed the lower construction gives one state for which every unitary fails at least that often, and the upper construction uses one common permutation. Randomizing the device similarly cannot improve the leading term.

## Which permutation to use

Order all binary strings by increasing Hamming weight, breaking ties lexicographically. Map the first 2 raised to n−m strings bijectively onto the strings beginning with m zeros. Map the remaining strings bijectively onto the complement. This prescription defines a unitary on the original spins, even for superpositions. No coherent branch needs to observe the input weight. The cost of compiling the permutation into a restricted gate set and any work budget are separate questions.

For the product input, the excluded tail begins a linear distance above the mean, so a standard binomial concentration bound gives exponentially small failure. The same unitary on states passing the local checks only has a polynomial guarantee. The distinction comes from the amount of probability that can occupy one very large excitation shell.

## Proof route

[Matching a Hermite tail bound with an integer shell](moment-shells.md) gives the argument. [Prior work](../references/README.md) identifies the tools used. The [finite checks](../verification/README.md) probe the model and its boundary cases.
