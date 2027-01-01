# Reading map

[Worked tutorial](tutorial.md) · [Scientific statement](../science/README.md)

## Source bridge

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), the author's 2018 prepublication draft. Read §§2.1.3 and 2.3.1 for reductions and projective tests, and §5.1.1 for entropy. Here the test is a single projector of rank 2 raised to n−m. The binary entropy measures how many input strings fit under that rank. The Hermite and quadrature arguments are given in the proof because controlling all correlated inputs requires more than the product-state typical set.

The first 11 steps connect the physical inputs with the mathematical question. The remaining 19 follow the proof from its local mechanism to the complete operational claim. Read each stage in order. Each row builds on the preceding step unless another dependency is named.

## Background

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M01 | What does a spin temperature specify? | Encode the local thermal state by its excitation probability. | [Model](../science/README.md) |
| M02 | How is a local check represented? | Trace out the untested sites and retain the full matrix. | [§2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M03 | What does independence certify? | Translate the product promise into classical pattern probabilities. | [Model](../science/README.md) |
| M04 | Which correlations survive? | Allow correlations among larger subsets and off-diagonal coherence. | [Model](../science/README.md) |
| M05 | What operations are available? | Separate closed-unitary control from an energy-conserving exchange. | [Model](../science/README.md) |
| M06 | What counts as success? | Use a single projector for a simultaneous ground event. | [§2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M07 | How many states can fit? | Count the unconstrained output spins to find the rank. | [Model](../science/README.md) |
| M08 | What determines a shell size? | Relate Hamming weight to a binomial coefficient. | [Dimension threshold](../science/moment-shells.md) |
| M09 | What role does entropy play? | Convert shell multiplicity to a logarithmic rate. | [§5.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M10 | Why use the lower root? | Locate the threshold between the mean and half filling. | [Model](../science/README.md) |
| M11 | What changes under a worst-case input? | Distinguish product reliability from local certification. | [Model](../science/README.md) |

## Research argument

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M12 | How can a single operation serve every input? | Rank strings by increasing weight before permuting. | [Model](../science/README.md) |
| M13 | Why bracket the entropy root? | Choose thresholds with slack larger than logarithmic corrections. | [Dimension threshold](../science/moment-shells.md) |
| M14 | What escapes any unitary? | Compare a uniform shell with the success projector's rank. | [Dimension threshold](../science/moment-shells.md) |
| M15 | Where can coherence enter? | Check that the transported projector is diagonal. | [Local tests](../science/moment-shells.md) |
| M16 | Which powers of weight are fixed? | Expand repeated indices using the bit identity. | [Local tests](../science/moment-shells.md) |
| M17 | Why use standardized weight? | Make the central moments converge to finite constants. | [Local tests](../science/moment-shells.md) |
| M18 | Which terms survive centering? | Count pairings and exclude singleton factors. | [Local tests](../science/moment-shells.md) |
| M19 | Why choose a monic square? | Keep tail growth fixed while reducing the expectation. | [Upper bound](../science/moment-shells.md) |
| M20 | How is its expectation computed? | Integrate the Gaussian defining relation by parts. | [Upper bound](../science/moment-shells.md) |
| M21 | What is the sharp upper coefficient? | Evaluate the polynomial at the lower threshold. | [Upper bound](../science/moment-shells.md) |
| M22 | How much mass fits on the hot shell? | Subtract a fixed fraction of the proposed coefficient. | [Obstruction](../science/moment-shells.md) |
| M23 | Which residual moment changes at leading order? | Compare the powers of the remote standardized node. | [Obstruction](../science/moment-shells.md) |
| M24 | What do quadrature roots achieve? | Separate interpolation from the orthogonal remainder. | [Quadratures](../science/moment-shells.md) |
| M25 | Why use two consecutive orders? | Obtain the reduced top moment and a full set of nodes. | [Quadratures](../science/moment-shells.md) |
| M26 | What makes all weights stable? | Combine strict positivity with an invertible power matrix. | [Rounding](../science/moment-shells.md) |
| M27 | Why solve after rounding? | Recover exact moments on the physical integer lattice. | [Rounding](../science/moment-shells.md) |
| M28 | How do patterns recover whole density matrices? | Use exchangeable diagonal states and factorial moments. | [State](../science/moment-shells.md) |
| M29 | Which order of limits is necessary? | Protect positivity before taking the sharp coefficient. | [State](../science/moment-shells.md) |
| M30 | What is certified by local tests? | Compare the matching universal device and adversarial state. | [Model](../science/README.md) |
